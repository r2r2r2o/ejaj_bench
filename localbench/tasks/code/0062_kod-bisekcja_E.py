"""kod-bisekcja — Wyszukiwanie binarne z invariantami

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-bisekcja", domain="kod", difficulty=2, lang="pl",
        title="Wyszukiwanie binarne z invariantami",
        prompt=(
            "Napisz `bsearch(arr, x)` zwracające indeks elementu lub -1. Tablica posortowana rosnąco.\n" + PY_ONLY
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    a = [1, 3, 5, 7, 9, 11]
    assert bsearch(a, 7) == 3 and bsearch(a, 1) == 0 and bsearch(a, 11) == 5
    assert bsearch(a, 4) == -1 and bsearch([], 1) == -1 and bsearch([2], 2) == 0
    print('PASS')

_test()
""",
        solution="""
def bsearch(arr, x):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == x:
            return mid
        if arr[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
""",
        expect="indeks lub -1",
    )
]


def fill() -> None:
    register(_T)
