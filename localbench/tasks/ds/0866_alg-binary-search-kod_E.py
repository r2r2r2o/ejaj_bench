"""alg-binary-search-kod — Algorytmy: wyszukiwanie binarne (kod)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="alg-binary-search-kod", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: wyszukiwanie binarne (kod)",
         prompt=("Napisz `bsearch(xs, target)`, która zwraca indeks elementu w posortowanej liście albo −1. "
                 "Złożoność O(log n). Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    xs = list(range(0, 100, 2))
    assert bsearch(xs, 0) == 0
    assert bsearch(xs, 98) == 49
    assert bsearch(xs, 50) == 25
    assert bsearch(xs, 51) == -1
    assert bsearch([], 5) == -1
    assert bsearch([7], 7) == 0
    observed = _rpc_tracked_list(list(range(0, 2048, 2)))
    assert bsearch(observed, 2047) == -1
    assert observed.reads <= 40, ('zbyt wiele odczytów', observed.reads)
    print('PASS')

_test()
""",
         solution="""
def bsearch(xs, target):
    lo, hi = 0, len(xs) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if xs[mid] == target:
            return mid
        if xs[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
""")
]


def fill() -> None:
    register(_T)
