#!/usr/bin/env python3
"""Audyt wycieków: czy prompt zdradza odpowiedź?

Miara główna jest EMPIRYCZNA, nie słownikowa: przepuszczamy sam prompt przez
evaluator zadania i patrzymy, ile punktów dostaje. To jedyna miara odporna na
różnicę między `must_have` (atrybut `requires`) a `kw()` (atrybut `pairs`),
`any_group` i własnymi lambdami — cztery rodzaje oceniaczy, każdy z inną
reprezentacją wymagań.

  prompt >= 0.50  -> ZDANE ZA DARMO: model dostaje zaliczenie za przepisanie treści
  prompt 0.34-0.50 -> CZĘŚCIOWY WYCIEK: blisko progu zaliczenia
  prompt < 0.34   -> OK

Dodatkowo trzy miary pomocnicze, które łapią wycieki NIEpunktowane:
  * N-GRAMY  — wspólne ciągi 5+ słów między promptem a rozwiązaniem,
  * LICZBY   — wynik liczbowy podany w treści zadania,
  * GRUPY    — fraza oceny w prompcie (dla `requires` i `pairs`).

Użycie:
    python3 tools/audit_promptow.py                # cały rejestr (wolne: odpala _evaluate)
    python3 tools/audit_promptow.py --dziedzina matematyka
    python3 tools/audit_promptow.py --key kod-fizzbuzz
    python3 tools/audit_promptow.py --prog 0.34 --top 40
    python3 tools/audit_promptow.py --json results/audyt_promptow.json

Dla `kind=code`/`bash` uruchamia ewaluację w tmpdir (fail-closed bez izolacji).
Zawężaj flagami `--dziedzina`/`--key`; wyniki bliźniacze do `validate_tasks.py`,
ale mierzące wyciek promptu, nie poprawność wzorca.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.quality import _evaluate  # noqa: E402
from localbench.static_eval import _norm  # noqa: E402
from localbench.tasks import TASKS  # noqa: E402

STOP = set("""
a aby albo ale bo bowiem by byc byl byla bylo byly bym bys być był była było były będzie
ci cie ciebie cię dla do dokad dokąd gdy gdzie go i ich ile im inna inne inny jego jej jest
jesli jeśli już ja jak jaka jakie jako je jeden jedna jedno jednak jego jej jeszcze ku lat
lecz lub ma maja mają mi miedzy między mnie może moze mu my na nad nam nami nas nasz nie
niego niej nich no o od ona one oni ono oraz oto po pod ponad przed przez przy są sie się
sobie sposób tak takie także tam te tego tej ten teraz tez też to tu tych tym u w we wie
więc z za ze zeby żeby wobec podczas ktory który która ktore które którym których
""".split())

WORD = re.compile(r"[a-ząćęłńóśźż0-9_]+")
TRYWIALNE = {"10", "100", "1000", "12", "2", "3", "4", "5", "6", "7", "8", "9", "1",
             "50", "60", "90", "45", "120", "180", "360", "24", "48", "30", "15", "20"}


def slowa(text: str) -> list[str]:
    return [w for w in WORD.findall(_norm(text or "")) if len(w) >= 3 and w not in STOP]


def ngramy(a: str, b: str, n: int = 5) -> list[str]:
    wa, wb = slowa(a), slowa(b)
    if len(wa) < n or len(wb) < n:
        return []
    sa = {tuple(wa[i:i + n]) for i in range(len(wa) - n + 1)}
    sb = {tuple(wb[i:i + n]) for i in range(len(wb) - n + 1)}
    return [" ".join(s) for s in list(sa & sb)[:5]]


def liczby(text: str) -> set[str]:
    return {m for m in re.findall(r"(?<![\w.])\d+(?:[.,]\d+)?(?![\w.])", _norm(text))}


def frazy_oceny(task) -> list[list[str]]:
    """Frazy wymagane przez oceniacz — niezależnie od jego typu."""
    ev = task.evaluator
    grupy = getattr(ev, "requires", None) or getattr(ev, "pairs", None)
    if not grupy:
        return []
    out = []
    for g in grupy:
        alts = g[1] if isinstance(g, tuple) else g
        if isinstance(alts, str):
            alts = [alts]
        out.append(list(alts))
    return out


def ocen(task) -> dict:
    pr = _norm(task.prompt)
    sol = task.solution or task.expect or ""

    try:
        wynik_promptu, det = _evaluate(task, task.prompt)
    except Exception as exc:  # evaluator padł na własnym prompcie
        wynik_promptu, det = -1.0, f"WYJATEK: {exc}"

    trafione = [g for g in frazy_oceny(task) if any(_norm(a) in pr for a in g)]
    ng = ngramy(task.prompt, sol)
    lb = sorted((liczby(task.prompt) & liczby(sol)) - TRYWIALNE)

    # ocena łączna 0-100: empiryczna ocena promptu jest nadrzędna
    punkty = 0.0
    if wynik_promptu >= 0:
        punkty += 100.0 * wynik_promptu
    punkty += min(12.0, 4.0 * len(ng))
    punkty += min(10.0, 3.5 * len(lb))

    if wynik_promptu >= 0.5:
        klasa = "ZDANE ZA DARMO"
    elif wynik_promptu >= 0.34:
        klasa = "CZĘŚCIOWY"
    elif ng or (lb and wynik_promptu > 0):
        klasa = "NIEPUNKTOWANY"
    else:
        klasa = "OK"

    return {
        "key": task.key,
        "domain": task.domain,
        "level": task.level,
        "prompt_score": round(wynik_promptu, 2),
        "ryzyko": round(min(100.0, punkty), 1),
        "klasa": klasa,
        "grupy": trafione,
        "ngramy": ng,
        "liczby": lb,
        "detail": det[:100],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=0)
    ap.add_argument("--prog", type=float, default=0.34)
    ap.add_argument("--json", default=None)
    ap.add_argument("--key", action="append", default=None)
    ap.add_argument("--dziedzina", action="append", default=None)
    args = ap.parse_args()

    zadania = TASKS
    if args.key:
        zadania = [t for t in zadania if t.key in args.key]
    if args.dziedzina:
        zadania = [t for t in zadania if t.domain in args.dziedzina]

    wyniki = [ocen(t) for t in zadania]
    wyniki.sort(key=lambda r: (-r["prompt_score"], -r["ryzyko"]))

    klasy = {}
    for r in wyniki:
        klasy[r["klasa"]] = klasy.get(r["klasa"], 0) + 1

    print(f"Zadan: {len(wyniki)}")
    for nazwa in ("ZDANE ZA DARMO", "CZĘŚCIOWY", "NIEPUNKTOWANY", "OK"):
        print(f"  {nazwa:<20} {klasy.get(nazwa, 0)}")
    bez_oceny = sum(1 for r in wyniki if r["prompt_score"] < 0)
    if bez_oceny:
        print(f"  (evaluator wywalił się na prompcie: {bez_oceny})")

    zle = [r for r in wyniki if r["prompt_score"] >= args.prog or r["klasa"] == "NIEPUNKTOWANY"]
    print(f"\nPowyzej progu {args.prog} lub niepunktowany wyciek: {len(zle)}")
    pokaz = zle[:args.top] if args.top else zle
    for r in pokaz:
        print(f"[{r['prompt_score']:.2f}] {r['domain']:<16} {r['key']}  ({r['klasa']})")
        if r["ngramy"]:
            print(f"        wspolne frazy: {r['ngramy'][:2]}")
        if r["liczby"]:
            print(f"        liczby w obu: {r['liczby'][:6]}")
        if r["grupy"]:
            print(f"        grup w prompcie: {len(r['grupy'])}")

    if args.json:
        os.makedirs(os.path.dirname(args.json) or ".", exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(wyniki, fh, ensure_ascii=False, indent=1)
        print(f"\nRaport: {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
