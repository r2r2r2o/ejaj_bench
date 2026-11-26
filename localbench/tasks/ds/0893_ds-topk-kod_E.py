"""ds-topk-kod — Struktury: k największych elementów (kopiec)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="ds-topk-kod", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: k największych elementów (kopiec)",
         prompt=("Napisz `top_k(xs, k)`, która zwraca k największych elementów malejąco (użyj heapq). "
                 "Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert top_k([5, 1, 9, 3, 7], 2) == [9, 7]
    assert top_k([1, 2], 5) == [2, 1]
    assert top_k([], 3) == []
    assert top_k([4, 4, 2], 2) == [4, 4]
    print('PASS')

_test()
""",
         solution="""
import heapq


def top_k(xs, k):
    if k <= 0:
        return []
    return heapq.nlargest(k, xs)
""")
]


def fill() -> None:
    register(_T)
