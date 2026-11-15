"""Podnosi `max_tokens` na podstawie DOWODÓW z przebiegu (nie szacunku).

Polityka:
    * zadanie z `finish_reason == "length"`  →  limit × 1.75 (zaokrąglone w górę do 50)
    * zadanie ukończone, ale zużyło ≥ 90% limitu  →  max(limit, tokens_out × 1.75)
    * pozostałe zadania NIE SĄ RUSZANE (limit był wystarczający)

Dlaczego 1.75: ucięte odpowiedzi dobijały dokładnie do limitu (mediana zużycie/limit
= 1.00), więc potrzebują co najmniej tyle samo jeszcze raz na dokończenie. 1.75 to
kompromis: pełne 2× rozdmuchuje budżet na zadaniach, które urwały się na ostatnim
zdaniu, a 1.5 ucina te, które potrzebowały całego drugiego akapitu.

Dlaczego nie tryb szacunkowy: `potrzeba()` zakłada, że model pisze 4× więcej niż
wzorzec — na wzorcach U po 2000 znaków dawało to limity 2000+ dla wszystkich 1390
zadań (także `wiedza-stolice` 150 → 750). Dowód z przebiegu jest jedynym uczciwym
źródłem: podnosimy tam, gdzie odpowiedź FAKTYCZNIE została ucięta.

    python3 tools/podnies_max_tokens.py --przebieg results/x.json --dry-run
    python3 tools/podnies_max_tokens.py --przebieg results/x.json
    python3 tools/podnies_max_tokens.py --przebieg results/x.json --mnoznik 2.0
"""
from __future__ import annotations

import ast
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

KATALOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "localbench", "tasks")
ZAOKRAGL = 50
MNOZNIK = 1.75
PROG_NA_STYKU = 0.90


def w_gore(wartosc: float) -> int:
    return int(((wartosc + ZAOKRAGL - 1) // ZAOKRAGL) * ZAOKRAGL)


def plan(sciezka: str, mnoznik: float = MNOZNIK) -> dict[str, dict]:
    from localbench.tasks import TASKS

    zadania = {t.key: t for t in TASKS}
    dane = json.load(open(sciezka, encoding="utf-8"))
    out: dict[str, dict] = {}
    # UWAGA (wada #40): wcześniej `out[key] = …` nadpisywało wpis przy każdym
    # kolejnym modelu. Przy dwóch modelach z tym samym zadaniem uciętym na różnej
    # długości plan zależał od KOLEJNOŚCI modeli w pliku — zmierzone:
    #   models = [a(900), b(1500)] -> „zuzyte 1500”
    #   models = [b(1500), a(900)] -> „zuzyte 900”
    # a limit w OBU przypadkach 1250, czyli w drugim za mało dla modelu `b`.
    # Narzędzie ma podnosić limit tak, żeby zmieściła się NAJDŁUŻSZA odpowiedź,
    # więc trzymamy najgorszy przypadek, a nie ostatnio widziany.
    for model in dane.get("models") or []:
        for r in (model.get("quality") or {}).get("tasks") or []:
            key = r.get("key")
            if key not in zadania or r.get("error"):
                continue
            det = str(r.get("detail") or "")
            if det.startswith("POMINI"):
                continue
            t = zadania[key]
            stary = t.max_tokens
            zuzyte = r.get("tokens_out") or 0
            # IDEMPOTENCJA: jeśli limit był już podnoszony i odpowiedź zmieściłaby się
            # w OBECNYM limicie z zapasem, nic nie robimy. Bez tego drugie uruchomienie
            # na tym samym przebiegu podnosiło limity w nieskończoność (202 zadania × 1.75).
            if zuzyte and zuzyte < stary * 0.999:
                continue
            if r.get("finish_reason") == "length":
                nowy = w_gore(stary * mnoznik)
                powod = "uciete"
            elif zuzyte >= PROG_NA_STYKU * stary:
                nowy = w_gore(max(stary, zuzyte * mnoznik))
                powod = "na styku"
            else:
                continue
            if nowy <= stary:
                continue
            poprzedni = out.get(key)
            if poprzedni is not None:
                # ten sam klucz z innego modelu — bierzemy większe zużycie i większy limit
                if zuzyte <= (poprzedni.get("zuzyte") or 0):
                    continue
                nowy = max(nowy, poprzedni["nowy"])
                if powod == "na styku" and poprzedni.get("powod") == "uciete":
                    powod = "uciete"      # ucięcie jest ważniejsze niż „na styku”
            out[key] = {"stary": stary, "nowy": nowy, "powod": powod,
                        "zuzyte": r.get("tokens_out"), "domain": t.domain, "level": t.level}
    return out


def _wywolania(src: str):
    """(start, end, tekst) każdego wywołania Task( w pliku."""
    for m in re.finditer(r"Task\(", src):
        gleb = 0
        for i in range(m.start(), len(src)):
            if src[i] == "(":
                gleb += 1
            elif src[i] == ")":
                gleb -= 1
                if gleb == 0:
                    yield m.start(), i + 1, src[m.start():i + 1]
                    break


def zastosuj(zmiany: dict[str, dict], dry_run: bool = False) -> dict[str, dict]:
    zrobione: dict[str, dict] = {}
    for plik in sorted(glob.glob(os.path.join(KATALOG, "*.py"))):
        src = open(plik, encoding="utf-8").read()
        oryginal = src
        for key, info in zmiany.items():
            if f'key="{key}"' not in src:
                continue
            for start, end, blok in _wywolania(src):
                if f'key="{key}"' not in blok:
                    continue
                m = re.search(r"max_tokens=(\d+)", blok)
                if not m:
                    break
                stary = int(m.group(1))
                if info["nowy"] <= stary:
                    break
                nowy_blok = blok[:m.start(1)] + str(info["nowy"]) + blok[m.end(1):]
                src = src[:start] + nowy_blok + src[end:]
                zrobione[key] = {**info, "plik": os.path.basename(plik)}
                break
        if src != oryginal and not dry_run:
            ast.parse(src)
            open(plik, "w", encoding="utf-8").write(src)
    return zrobione


def main(argv: list[str]) -> int:
    if "--przebieg" not in argv:
        print("użycie: podnies_max_tokens.py --przebieg <plik.json> [--dry-run] [--mnoznik 1.75]")
        return 2
    sciezka = argv[argv.index("--przebieg") + 1]
    mnoznik = float(argv[argv.index("--mnoznik") + 1]) if "--mnoznik" in argv else MNOZNIK
    dry = "--dry-run" in argv

    zmiany = plan(sciezka, mnoznik)
    print(f"Zadan do podniesienia: {len(zmiany)}  (mnoznik {mnoznik})")
    for powod in ("uciete", "na styku"):
        pod = [v for v in zmiany.values() if v["powod"] == powod]
        if pod:
            print(f"  {powod:9s}: {len(pod):3d}  średni wzrost "
                  f"{round(sum(v['nowy'] - v['stary'] for v in pod) / len(pod))}")
    if dry:
        for key, v in list(zmiany.items())[:25]:
            print(f"  {v['domain']:14s} L{v['level']} {key:34s} {v['stary']:5d} -> {v['nowy']:5d}"
                  f"  (zużyte {v['zuzyte']})")
        print("\n--dry-run: nic nie zapisano")
        return 0

    zrobione = zastosuj(zmiany)
    brak = [k for k in zmiany if k not in zrobione]
    print(f"\nZmieniono: {len(zrobione)}/{len(zmiany)}")
    if brak:
        print(f"  nie znaleziono w plikach: {len(brak)} -> {brak[:10]}")
    zapis = argv[argv.index("--json") + 1] if "--json" in argv else None
    if zapis:
        json.dump(zrobione, open(zapis, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"  raport zmian: {zapis}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
