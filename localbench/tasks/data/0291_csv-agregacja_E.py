# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-agregacja
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""csv-agregacja — CSV: agregacja i formatowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(
        key="csv-agregacja", domain="csv", level=2, lang="pl",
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
            ),
            "inne.csv": (
                "region;miesiac;kwota\nNorth;01;0.10\nEast;01;9.50\n\"A;B\";01;100.25\nNorth;02;0.20\nWest;01;1200.00\n"
            )
        },
        test_code=r"""
def _test():
    import re
    from decimal import Decimal
    cases = (
        ('revenue.csv', [('North', '301.00'), ('South', '75.10'), ('East', '10.00')]),
        ('inne.csv', [('West', '1200.00'), ('A;B', '100.25'), ('East', '9.50'), ('North', '0.30')]),
    )
    for path, expected in cases:
        r = summary(path)
        assert len(r) == len(expected), r
        for item, (region, value) in zip(r, expected):
            assert isinstance(item, str), r
            match = re.fullmatch(r'([^:]+):\s*(-?\d+(?:\.\d{1,2})?)', item)
            assert match and match.group(1) == region and Decimal(match.group(2)) == Decimal(value), r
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
        expect="""
import csv

def summary(path):
    totals = {}
    with open(path, newline='', encoding='utf-8') as fh:
        for row in csv.DictReader(fh, delimiter=';'):
            totals[row['region']] = totals.get(row['region'], 0.0) + float(row['kwota'])
    ordered = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
    return [f"{region}: {round(total, 2)}" for region, total in ordered]
""",
    )
]


def fill() -> None:
    register(_T)
