"""csv-agregacja — CSV: agregacja i formatowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(
        key="csv-agregacja", domain="csv", difficulty=2, lang="pl",
        title="CSV: agregacja i formatowanie",
        prompt=(
            "Masz plik `revenue.csv` (kolumny: region;miesiac;kwota). Napisz `summary(path)`, które zwraca "
            "listę stringów `region: suma` posortowaną malejąco po sumie, z kwotami zaokrąglonymi do 2 miejsc "
            "(kropka dziesiętna, bez separatora tysięcy). Użyj modułu `csv` z `delimiter=';'`.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=800, kind="code",
        data_files={
            "revenue.csv": (
                "region;miesiac;kwota\nNorth;01;100.15\nSouth;01;50.00\nNorth;02;200.35\n"
                "South;02;25.10\nEast;01;10.00\nNorth;03;0.50\n"
            )
        },
        test_code=r"""
def _test():
    r = summary('revenue.csv')
    import re
    from decimal import Decimal
    assert len(r) == 3, r
    expected = [('North', Decimal('301.00')), ('South', Decimal('75.10')), ('East', Decimal('10.00'))]
    for item, (region, value) in zip(r, expected):
        assert isinstance(item, str), r
        match = re.fullmatch(r'([^:]+):\s*(-?\d+(?:\.\d{1,2})?)', item)
        assert match and match.group(1) == region and Decimal(match.group(2)) == value, r
    print('PASS')

_test()
""",
        solution="""
import csv

def summary(path):
    totals = {}
    with open(path, newline='', encoding='utf-8') as fh:
        for row in csv.DictReader(fh, delimiter=';'):
            totals[row['region']] = totals.get(row['region'], 0.0) + float(row['kwota'])
    ordered = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
    return [f"{region}: {round(total, 2)}" for region, total in ordered]
""",
        expect="North: 301.00, South: 75.10, East: 10.00 (równoważne zapisy dziesiętne są dozwolone)",
    )
]


def fill() -> None:
    register(_T)
