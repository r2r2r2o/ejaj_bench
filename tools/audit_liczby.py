"""Audyt „liczba-w-promptcie”: czy oczekiwana odpowiedź liczbowa NIE jest podana w treści.

To najczęstsza forma zdradzania odpowiedzi w zadaniach matematycznych: prompt podaje
dane (6 h, 12 h, 8 h), a oczekiwana odpowiedź przypadkiem jest jedną z tych liczb
(8 h). Evaluator `number_is`/`num` szuka wartości GDZIEKOLWIEK, więc samo przepisanie
treści zadania daje 1.00.

Wyjście: lista zadań, w których `expected` występuje wśród liczb promptu.

    python3 tools/audit_liczby.py [--json results/liczby.json] [--quiet]
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.tasks import TASKS          # noqa: E402
from localbench.util import numbers        # noqa: E402

# Wyjątki sprawdzone ręcznie: `expected` POKRYWA SIĘ z liczbą w treści, ale przypadkowo —
# wynik trzeba policzyć, a liczba w promptcie pełni inną rolę (element macierzy, podstawa
# logarytmu, wartość z danych). Zostawione świadomie, żeby nie zmieniać zadań bez potrzeby.
WYJATKI = {
    "mat-rzad": "2 to ELEMENT macierzy, nie wynik; rząd trzeba policzyć",
    "mat-ciag-geometryczny": "2 to wynik q = ∛(48/6), dane to 6 i 48",
    "mat-logarytm": "2 to podstawa logarytmu, wynik 5 + (−3) = 2",
    "stat-odchylenie": "2 to σ policzone z danych (średnia 5), nie wartość z treści",
}


def oczekiwane(task):
    """Zbiera wartości liczbowe, których evaluator wymaga (atrybut `expected`/`values`)."""
    ev = task.evaluator
    if ev is None:
        return []
    out = []
    for atrybut in ("expected", "values", "oczekiwane"):
        wart = getattr(ev, atrybut, None)
        if isinstance(wart, (int, float)):
            out.append(float(wart))
        elif isinstance(wart, (list, tuple)):
            out.extend(float(x) for x in wart if isinstance(x, (int, float)))
    return out


def main(argv: list[str]) -> int:
    import argparse
    ap = argparse.ArgumentParser(description="Audyt „liczba-w-promptcie”")
    ap.add_argument("--json", help="zapisz pełny raport do pliku")
    ap.add_argument("--quiet", action="store_true",
                    help="nie wypisuj listy zadań (tylko zapis do --json)")
    args = ap.parse_args(argv)
    zapis = args.json
    cicho = args.quiet

    problemy = []
    for t in TASKS:
        oczek = oczekiwane(t)
        if not oczek:
            continue
        w_prompcie = numbers(t.prompt) or []
        trafione = [x for x in oczek if any(abs(x - y) < 1e-9 for y in w_prompcie)]
        if trafione and t.key in WYJATKI:
            continue
        if trafione:
            problemy.append({
                "key": t.key, "domain": t.domain, "level": t.level,
                "oczekiwane": oczek, "zdradzone": trafione,
                "liczby_promptu": w_prompcie[:12],
            })
    problemy.sort(key=lambda r: (r["domain"], r["key"]))

    if not cicho:
        print(f"Zadania z evaluatorem liczbowym: "
              f"{sum(1 for t in TASKS if oczekiwane(t))}")
        print(f"ZDRADZONA ODPOWIEDŹ (expected jest liczbą z promptu): {len(problemy)}\n")
        for r in problemy:
            print(f"  {r['domain']:14s} L{r['level']} {r['key']:32s} "
                  f"expected={r['oczekiwane']} jest w promptcie ({r['liczby_promptu']})")

    if zapis:
        os.makedirs(os.path.dirname(zapis) or ".", exist_ok=True)
        with open(zapis, "w", encoding="utf-8") as f:
            json.dump({"problemy": problemy}, f, ensure_ascii=False, indent=1)
        if not cicho:
            print(f"\nRaport: {zapis}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
