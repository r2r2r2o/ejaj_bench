"""mat-mnozenie-kod — Macierze: mnożenie macierzy (kod)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="mat-mnozenie-kod", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: mnożenie macierzy (kod)",
         prompt=("Napisz `matmul(a, b)`, która mnoży dwie macierze (listy list) i zwraca listę list "
                 "(bez numpy). Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]
    assert matmul([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]) == [[58, 64], [139, 154]]
    assert matmul([[1]], [[2]]) == [[2]]
    print('PASS')

_test()
""",
         solution="""
def matmul(a, b):
    n, k, m = len(a), len(b), len(b[0])
    return [[sum(a[i][t] * b[t][j] for t in range(k)) for j in range(m)] for i in range(n)]
""")
]


def fill() -> None:
    register(_T)
