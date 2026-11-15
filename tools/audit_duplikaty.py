#!/usr/bin/env python3
"""Wykrywanie powtarzających się zadań.

Trzy rodzaje duplikacji, bo każdy wymaga innej naprawy:

  1. TEN SAM KLUCZ / TEN SAM PROMPT — dokładna kopia, błąd rejestru.
  2. TEN SAM TEMAT INACZEJ — wysokie podobieństwo tekstu (Jaccard na słowach
     treściowych). Tu trzeba zdecydować: scalić albo zróżnicować.
  3. TA SAMA ODPOWIEDŹ — różne prompty, ale `solution` pokrywa się w dużym
     stopniu, czyli zadania sprawdzają tę samą wiedzę.

Dodatkowo: powtórki W OBRĘBIE jednej dziedziny (najgroźniejsze, bo zaburzają
wynik dziedzinowy) są raportowane osobno od powtórek MIĘDZY dziedzinami
(często uzasadnionych — np. ten sam temat w C# i w Javie).

Użycie:
    python3 tools/audit_duplikaty.py
    python3 tools/audit_duplikaty.py --prog 0.55 --json results/duplikaty.json
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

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
zadanie odpowiedz podaj wyjasnij wyjaśnij czym jaki jaka jakie
""".split())

WORD = re.compile(r"[a-ząćęłńóśźż0-9_]+")


def slowa(text: str) -> set[str]:
    return {w for w in WORD.findall(_norm(text or "")) if len(w) >= 3 and w not in STOP}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prog", type=float, default=0.55)
    ap.add_argument("--json", default=None)
    ap.add_argument("--top", type=int, default=40)
    args = ap.parse_args()

    # --- 1. dokładne powtórki
    po_kluczu: dict[str, list[str]] = defaultdict(list)
    po_promptcie: dict[str, list[str]] = defaultdict(list)
    for t in TASKS:
        po_kluczu[t.key].append(t.domain)
        po_promptcie[_norm(t.prompt)].append(t.key)
    klucze = {k: v for k, v in po_kluczu.items() if len(v) > 1}
    prompty = {k: v for k, v in po_promptcie.items() if len(v) > 1}

    print(f"Zadan: {len(TASKS)}")
    print(f"Powtorzone klucze: {len(klucze)}")
    for k, v in list(klucze.items())[:10]:
        print(f"  {k} -> {v}")
    print(f"Identyczne prompty: {len(prompty)}")
    for p, keys in list(prompty.items())[:10]:
        print(f"  {keys}  | {p[:70]}")

    # --- 2/3. podobieństwo tekstu i rozwiązania
    # UWAGA: `solution` bywa PLACEHOLDEREM („PASS”, „TAK”, wynik liczbowy), a wtedy
    # Jaccard na rozwiązaniach daje 1.00 dla dowolnej pary — 458 zadań w tym
    # rejestrze ma rozwiązanie krótsze niż 4 słowa treści. Takie pary pomijamy,
    # bo porównujemy wtedy de facto puste zbiory, nie treść.
    zad = [(t, slowa(t.prompt), slowa(t.solution or t.expect or "")) for t in TASKS]
    zad_por = [(t, p, s) for t, p, s in zad if len(s) >= 4]
    pary = []
    for (t1, p1, s1), (t2, p2, s2) in itertools.combinations(zad_por, 2):
        jp = jaccard(p1, p2)
        js = jaccard(s1, s2) if s1 and s2 else 0.0
        if jp >= args.prog or js >= args.prog:
            pary.append({
                "a": t1.key, "b": t2.key,
                "da": t1.domain, "db": t2.domain,
                "jp": round(jp, 2), "js": round(js, 2),
                "ta": t1.prompt[:70], "tb": t2.prompt[:70],
                "w_obrębie": t1.domain == t2.domain,
            })
    pary.sort(key=lambda r: -max(r["jp"], r["js"]))

    print(f"  (pominięto {len(zad) - len(zad_por)} zadań z rozwiązaniem-placeholderem <4 słów)")
    w_obrebie = [p for p in pary if p["w_obrębie"]]
    miedzy = [p for p in pary if not p["w_obrębie"]]
    print(f"\nPodobne pary (prog {args.prog}): {len(pary)}")
    print(f"  W OBREBIE dziedziny: {len(w_obrebie)}   (najgrozniejsze)")
    print(f"  MIEDZY dziedzinami:  {len(miedzy)}   (czesto uzasadnione)")

    if w_obrebie:
        print("\n--- powtorki w obrebie dziedziny ---")
        for p in w_obrebie[:args.top]:
            print(f"[{p['da']:<14}] {p['jp']:.2f}/{p['js']:.2f}  {p['a']}  <->  {p['b']}")

    if miedzy:
        print("\n--- powtorki miedzy dziedzinami (top 10) ---")
        for p in miedzy[:10]:
            print(f"[{p['da']} / {p['db']}] {p['jp']:.2f}/{p['js']:.2f}  {p['a']} <-> {p['b']}")

    if args.json:
        os.makedirs(os.path.dirname(args.json) or ".", exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump({"pary": pary, "klucze": klucze, "prompty": prompty}, fh,
                      ensure_ascii=False, indent=1)
        print(f"\nRaport: {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
