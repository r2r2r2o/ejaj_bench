#!/usr/bin/env python3
"""Audyt swoistości słów-kluczy: które wzorce da się zaliczyć przypadkiem.

Problem: nie da się poprawić mechanizmu dopasowania, bo rejestr używa
RDZENI (`chunk` ma łapać `chunking`) obok słów, które są tylko fragmentem
innego wyrazu (`tekst` w `kontekst`). Poprawka mechanizmu psuje 3× więcej,
niż naprawia. Ale to samo da się załatwić w DANYCH: wskazać klucze, które
są zbyt ogólne, i je wymienić.

Trzy miary na klucz `w` należący do grupy zadania `t`:

  1. SM_IEC — ile NEUTRALNYCH zdań (bez treści odpowiedzi) trafia w `w`.
     Klucz trafiający w zdanie-śmieć to furtka.
  2. MIEDZY_ZADANIAMI — w ilu INNYCH zadaniach (rozwiązaniach) występuje `w`.
     Klucz obecny wszędzie nie rozróżnia odpowiedzi.
  3. SAMODZIELNY — czy sama ta grupa, zaliczona przez śmieć, wystarcza
     do przekroczenia progu. To decyduje, czy furtka ma SKUTEK.

Użycie:
    python3 tools/audit_klucze.py
    python3 tools/audit_klucze.py --prog 3 --json results/klucze.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Zdania neutralne: poprawna polszczyzna, słownictwo techniczne, ZERO treści
# odpowiedzi. Jeśli klucz w nie trafia, trafi też w byle odpowiedź.
NEUTRALNE = [
    "To zależy od kontekstu i od wymagań.",
    "Odpowiedź: 123456789",
    "Nie wiem, nie potrafię odpowiedzieć.",
    "To zależy od sytuacji, trudno powiedzieć.",
    "Warto zwrócić uwagę na szczegóły implementacji.",
    "Tak, to możliwe, ale zależy to od przypadku.",
    "Oto przykładowe rozwiązanie tego zagadnienia.",
    "Należy postępować ostrożnie i sprawdzić wynik.",
]


def _grupy_zadania(zad) -> list[tuple[str, list[str]]]:
    """Grupy oceniacza w jednolitej postaci: [(etykieta, [słowa]), ...]."""
    ev = zad.evaluator
    pary = getattr(ev, "pairs", None)
    if pary:
        return [(str(lbl), [str(w) for w in ws]) for lbl, ws in pary]
    wym = getattr(ev, "requires", None)
    if wym:
        out = []
        for i, g in enumerate(wym):
            ws = [g] if isinstance(g, str) else [x for x in g if isinstance(x, str)]
            out.append((f"grupa{i}", [str(w) for w in ws]))
        return out
    return []          # lambda — poza zasięgiem audytu (705 zadań w tym rejestrze)


def main() -> int:
    ap = argparse.ArgumentParser(description="Audyt swoistości słów-kluczy")
    ap.add_argument("--prog", type=int, default=2,
                    help="ile neutralnych zdań musi trafiać klucz, by uznać go za ogólny")
    ap.add_argument("--json", help="zapisz pełny raport do pliku")
    args = ap.parse_args()

    from localbench.quality import PASS_THRESHOLD
    from localbench.static_eval import trafienie
    from localbench.tasks import get_tasks

    zadania = [z for z in get_tasks() if z.kind == "text" and z.solution]
    # rozwiązania innych zadań — do miary „między zadaniami”
    solutions = [(z.key, z.solution or "") for z in zadania]

    podejrzane: list[dict] = []
    for zad in zadania:
        grupy = _grupy_zadania(zad)
        if not grupy:
            continue
        for etykieta, slowa in grupy:
            for w in slowa:
                trafione = [p for p in NEUTRALNE if trafienie(w, p)]
                if not trafione:
                    continue
                obce = sum(1 for k, s in solutions if k != zad.key and trafienie(w, s))
                podejrzane.append({
                    "zadanie": zad.key,
                    "grupa": etykieta,
                    "klucz": w,
                    "smiec": len(trafione),
                    "przyklad": trafione[0][:60],
                    "inne_zadania": obce,
                    "grup_w_zadaniu": len(grupy),
                    # samo zaliczenie tej grupy wystarcza na próg?
                    "wystarczy_na_prog": 1.0 / len(grupy) >= PASS_THRESHOLD,
                })

    podejrzane.sort(key=lambda r: (-r["smiec"], -r["inne_zadania"]))
    ostre = [r for r in podejrzane if r["smiec"] >= args.prog]

    print(f"Klucze trafiajace w zdanie-smiec: {len(podejrzane)}")
    print(f"  z tego trafiajace w >= {args.prog} zdan: {len(ostre)}")
    print(f"  z tego SAMO wystarcza na prog (grupa = cala ocena): "
          f"{sum(1 for r in podejrzane if r['wystarczy_na_prog'])}")
    print()
    print("NAJGORSZE (klucz ogolny + wystarcza na prog):")
    kryt = [r for r in podejrzane if r["wystarczy_na_prog"]]
    for r in kryt[:15]:
        print(f"  {r['zadanie']:32} {r['klucz']!r:14} smiec={r['smiec']} "
              f"obce={r['inne_zadania']:3}")
    if not kryt:
        print("  (brak — zaden pojedynczy klucz nie zalicza calej oceny)")

    if args.json:
        os.makedirs(os.path.dirname(os.path.abspath(args.json)), exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump({"prog": args.prog, "podejrzane": podejrzane,
                       "ostre": ostre, "na_prog": kryt}, fh,
                      ensure_ascii=False, indent=1)
        print(f"\nRaport: {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
