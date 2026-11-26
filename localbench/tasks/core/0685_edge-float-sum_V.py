"""edge-float-sum — Edge case: suma pieniędzy bez błędów zmiennoprzecinkowych

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-float-sum", domain="kod", difficulty=4, lang="pl", tags=["edge"],
         python_require_decimal=True,
         title="Edge case: suma pieniędzy bez błędów zmiennoprzecinkowych",
         prompt=("Napisz funkcję `sum_money(values)`, która sumuje kwoty w złotych (stringi jak '10.55', '0.1'), "
                 "zwraca string z dwoma miejscami po przecinku i NIE ma błędu 0.1+0.2. Użyj `Decimal`.\n"
                 "Zwróć kod w ```python."),
         max_tokens=550, kind="code",
         test_code="""
def _test():
    assert sum_money(['0.10', '0.20']) == '0.30', sum_money(['0.10', '0.20'])
    assert sum_money(['10.55', '4.45']) == '15.00'
    assert sum_money([]) == '0.00'
    print('PASS')

_test()
""",
         solution="""from decimal import Decimal


def sum_money(values):
    total = sum((Decimal(v) for v in values), Decimal('0'))
    return str(total.quantize(Decimal('0.01')))
""")
]


def fill() -> None:
    register(_T)
