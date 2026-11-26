"""mat-det-kod — Macierze: wyznacznik rekurencyjnie (kod)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="mat-det-kod", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: wyznacznik rekurencyjnie (kod)",
         prompt=("Napisz `det(m)`, która liczy wyznacznik macierzy kwadratowej dowolnego rozmiaru "
                 "(rekurencyjnie, bez numpy). Zwróć kod w ```python."),
         max_tokens=900, kind="code",
         test_code="""
def _test():
    assert det([[5]]) == 5
    assert det([[1, 2], [3, 4]]) == -2
    assert det([[3, 8], [4, 6]]) == -14
    assert det([[1, 2, 3], [4, 5, 6], [7, 8, 10]]) == -3
    assert det([[2, 0, 0, 0], [0, 3, 0, 0], [0, 0, 4, 0], [0, 0, 0, 5]]) == 120
    print('PASS')

_test()
""",
         solution="""
def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    total = 0
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in m[1:]]
        total += ((-1) ** j) * m[0][j] * det(minor)
    return total
""")
]


def fill() -> None:
    register(_T)
