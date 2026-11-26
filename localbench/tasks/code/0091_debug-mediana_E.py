"""debug-mediana — Naprawa błędu w gotowym kodzie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="debug-mediana", domain="debug", difficulty=2, lang="pl",
        title="Naprawa błędu w gotowym kodzie",
        prompt=(
            "Poniższa funkcja źle liczy medianę dla parzystej liczby elementów i rzuca wyjątek dla pustej listy. "
            "Zwróć CAŁĄ poprawioną funkcję (ta sama nazwa, ta sama sygnatura) w bloku ```python.\n\n"
            "```python\n"
            "def median(values):\n"
            "    values = sorted(values)\n"
            "    n = len(values)\n"
            "    mid = n // 2\n"
            "    if n % 2 == 1:\n"
            "        return values[mid]\n"
            "    return values[mid]\n"
            "```"
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    assert median([3, 1, 2]) == 2
    assert median([1, 2, 3, 4]) == 2.5
    assert median([]) is None
    assert median([7]) == 7
    assert median([10, 2, 8, 4]) == 6
    print('PASS')

_test()
""",
        solution="""
def median(values):
    values = sorted(values)
    n = len(values)
    if n == 0:
        return None
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2
""",
        expect="średnia dwóch środkowych + None",
    )
]


def fill() -> None:
    register(_T)
