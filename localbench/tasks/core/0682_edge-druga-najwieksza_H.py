"""edge-druga-najwieksza — Edge case: druga największa liczba

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-druga-najwieksza", domain="kod", difficulty=3, lang="pl", tags=["edge"],
         python_forbid_names=["sorted", "sort"],
         title="Edge case: druga największa liczba",
         prompt=("Napisz funkcję `second_max(xs)`, która zwraca drugą największą **różną** wartość albo `None`, "
                 "gdy nie istnieje. Musi działać w O(n) i nie sortować.\nZwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert second_max([3, 1, 4, 4, 2]) == 3, second_max([3, 1, 4, 4, 2])
    assert second_max([5, 5]) is None
    assert second_max([]) is None
    assert second_max([1]) is None
    assert second_max([-1, -3, -2]) == -2
    assert second_max([10, 20]) == 10
    print('PASS')

_test()
""",
         solution="""def second_max(xs):
    m1 = m2 = None
    for x in xs:
        if m1 is None or x > m1:
            m1, m2 = x, m1
        elif x != m1 and (m2 is None or x > m2):
            m2 = x
    return m2
""")
]


def fill() -> None:
    register(_T)
