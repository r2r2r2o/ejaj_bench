"""kod-kafelki — Programowanie dynamiczne: minimalne koszty

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-kafelki", domain="kod", difficulty=3, lang="pl",
        title="Programowanie dynamiczne: minimalne koszty",
        prompt=(
            "Masz listę kosztów `costs`, gdzie `costs[i]` to koszt wejścia na stopień i. Możesz wejść "
            "na stopień 0 lub 1, potem na i+1 lub i+2. Koszt dotarcia na szczyt = suma kosztów odwiedzonych stopni. "
            "Napisz `min_cost(costs)` zwracające minimalny koszt dotarcia na szczyt.\n" + PY_ONLY
        ),
        max_tokens=900, kind="code",
        test_code="""
def _test():
    assert min_cost([10, 15, 20]) == 15, min_cost([10, 15, 20])
    assert min_cost([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6, min_cost([1, 100, 1, 1, 1, 100, 1, 1, 100, 1])
    assert min_cost([0, 0]) == 0
    assert min_cost([5]) == 5
    print('PASS')

_test()
""",
        solution="""
def min_cost(costs):
    n = len(costs)
    if n <= 2:
        return min(costs) if costs else 0
    a, b = costs[0], costs[1]
    for i in range(2, n):
        a, b = b, costs[i] + min(a, b)
    return min(a, b)
""",
        expect="15 i 6",
    )
]


def fill() -> None:
    register(_T)
