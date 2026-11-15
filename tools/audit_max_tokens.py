"""Audyt limitu `max_tokens` — czy zadanie ma zapas na odpowiedź, której wymaga.

DWA tryby:

1. **Dowodowy** (`--przebieg <plik.json>`) — najlepszy. Bierze PRAWDZIWY przebieg
   i sprawdza każde zadanie, które skończyło się `finish_reason=length`: nowy limit
   musi być większy niż `tokens_out`, na którym się ucięło. Zero zgadywania.

2. **Szacunkowy** (bez argumentu) — gdy nie ma przebiegu. Kalibrowany na realnym
   przebiegu 681 zadań (model bielik-4.5b):
     * udane odpowiedzi wykorzystują med. 42% limitu, p90 = 83%, p99 = 1.00;
     * ucięte: mediana zużycia 350 tokenów przy medianie limitu 400,
       a wzorzec (`solution`) ma ~79 tokenów — model pisze 4× więcej niż wzorzec.
   Szacunek: `potrzeba = len(solution)/3 + max(SZKIC_MIN[L], 3·len(solution)/3) + 40`.

    python3 tools/audit_max_tokens.py
    python3 tools/audit_max_tokens.py --przebieg /home/user/uploads/bench-*.json
    python3 tools/audit_max_tokens.py --json results/max_tokens.json
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.tasks import TASKS  # noqa: E402

# Kalibracja z przebiegu (681 zadań, 221 ucięć): model pisze ~4× więcej niż wzorzec.
MNOZNIK_SZKICU = {1: 2.5, 2: 3.0, 3: 3.5, 4: 4.0, 5: 4.5, 6: 5.0}
SZKIC_MIN = {1: 120, 2: 200, 3: 300, 4: 400, 5: 500, 6: 650}
ZNAKOW_NA_TOKEN = 3.0
ZNAKOW_NA_TOKEN_KOD = 3.5


def potrzeba(task) -> int:
    """Szacunek: ile tokenów trzeba na odpowiedź WRAZ z wyprowadzeniem."""
    wzorzec = task.solution or task.expect or ""
    if not wzorzec:
        return 0
    wsp = ZNAKOW_NA_TOKEN_KOD if task.kind == "code" else ZNAKOW_NA_TOKEN
    odpowiedz = len(wzorzec) / wsp
    poziom = task.level or 3
    szkic = max(SZKIC_MIN.get(poziom, 300), int(odpowiedz * MNOZNIK_SZKICU.get(poziom, 3.5)))
    if task.kind == "code":
        return int(odpowiedz) + szkic
    return int(odpowiedz) + szkic + 40


def z_przebiegu(sciezka: str) -> list[dict]:
    """Zadania, które REALNIE się ucięły, i ile tokenów potrzebowały.

    Jedno zadanie = jeden wpis, nawet jeśli plik ma kilka modeli (wada #41).
    Wcześniej wpis powstawał PER MODEL, więc ten sam klucz pojawiał się dwa razy
    i liczniki były podwojone: „Zadań uciętych w przebiegu: 2” dla JEDNEGO zadania
    uciętego w dwóch modelach. `podnies_max_tokens` liczy zadania, nie rekordy,
    więc oba narzędzia podawały różne liczby dla tego samego pliku.
    Zostaje NAJGORSZY przypadek (największe zużycie) — limit musi zmieścić
    najdłuższą odpowiedź, a nie ostatnio napotkaną.
    """
    dane = json.load(open(sciezka, encoding="utf-8"))
    b = {t.key: t for t in TASKS}
    out: dict[str, dict] = {}
    for model in dane.get("models") or []:
        quality = model.get("quality")
        if not isinstance(quality, dict):
            # plik scalony/ręczny: `quality` bywa tekstem — wcześniej leciał
            # `AttributeError: 'str' object has no attribute 'get'`
            continue
        for r in quality.get("tasks") or []:
            if not isinstance(r, dict):
                continue
            if r.get("finish_reason") != "length" or r.get("key") not in b:
                continue
            t = b[r["key"]]
            zuzyte = r.get("tokens_out") or 0
            poprzedni = out.get(t.key)
            if poprzedni is not None and zuzyte <= poprzedni["zuzyte"]:
                continue
            out[t.key] = {
                "key": t.key, "domain": t.domain, "level": t.level, "kind": t.kind,
                "limit": t.max_tokens, "zuzyte": zuzyte,
                "zapas": t.max_tokens - zuzyte,
                "pokryte": t.max_tokens > zuzyte,
            }
    return list(out.values())


def main(argv: list[str]) -> int:
    zapis = argv[argv.index("--json") + 1] if "--json" in argv else None
    przebieg = argv[argv.index("--przebieg") + 1] if "--przebieg" in argv else None

    if przebieg:
        rek = z_przebiegu(przebieg)
        niekryte = [r for r in rek if not r["pokryte"]]
        print(f"Zadań uciętych w przebiegu: {len(rek)}")
        print(f"  POKRYTE (nowy limit > zużycie): {len(rek) - len(niekryte)}")
        print(f"  NIEKRYTE: {len(niekryte)}")
        if niekryte:
            for r in niekryte[:20]:
                print(f"    {r['domain']:12s} L{r['level']} {r['key']:32s} "
                      f"zuzyte={r['zuzyte']} limit={r['limit']}")
        if zapis:
            os.makedirs(os.path.dirname(zapis) or ".", exist_ok=True)
            json.dump({"niekryte": niekryte, "wszystkie": rek}, open(zapis, "w", encoding="utf-8"),
                      ensure_ascii=False, indent=1)
            print(f"\nRaport: {zapis}")
        return 0

    rekordy = []
    for t in TASKS:
        if not (t.solution or t.expect):
            continue
        pot = potrzeba(t)
        rekordy.append({"key": t.key, "domain": t.domain, "level": t.level, "kind": t.kind,
                        "limit": t.max_tokens, "potrzeba": pot, "zapas": t.max_tokens - pot})
    ciasne = sorted([r for r in rekordy if r["zapas"] < 0], key=lambda r: r["zapas"])
    print(f"Zadań sprawdzonych: {len(rekordy)}")
    print(f"  ZA CIASNE (limit < szacunek): {len(ciasne)}")
    print(f"  NA STYKU (zapas < 60): {sum(1 for r in rekordy if 0 <= r['zapas'] < 60)}")
    if ciasne:
        print()
        for r in ciasne[:20]:
            print(f"  {r['domain']:12s} L{r['level']} {r['key']:32s} "
                  f"limit={r['limit']:5d} potrzeba={r['potrzeba']:5d} zapas={r['zapas']:6d}")
    if zapis:
        os.makedirs(os.path.dirname(zapis) or ".", exist_ok=True)
        json.dump({"ciasne": ciasne, "wszystkie": rekordy}, open(zapis, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print(f"\nRaport: {zapis}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
