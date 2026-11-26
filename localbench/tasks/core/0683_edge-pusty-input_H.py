"""edge-pusty-input — Edge case: puste wejście i typy

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-pusty-input", domain="kod", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: puste wejście i typy",
         prompt=("Napisz funkcję `avg(nums)`, która zwraca średnią, a dla pustej listy `None` (żadnych wyjątków). "
                 "Musi akceptować int i float.\nZwróć kod w ```python."),
         max_tokens=450, kind="code",
         test_code="""
def _test():
    assert avg([1, 2, 3]) == 2
    assert avg([]) is None
    assert avg([1.5, 2.5]) == 2.0
    assert avg([1]) == 1
    print('PASS')

_test()
""",
         solution="""def avg(nums):
    if not nums:
        return None
    return sum(nums) / len(nums)
""")
]


def fill() -> None:
    register(_T)
