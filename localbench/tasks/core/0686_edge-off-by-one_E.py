"""edge-off-by-one — Debug: off-by-one

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-off-by-one", domain="kod", difficulty=2, lang="pl", tags=["edge"],
         title="Debug: off-by-one",
         prompt=("Funkcja ma zwracać ostatnie `n` elementów listy. Co jest źle i jaka jest poprawka?\n\n"
                 "```python\ndef last_n(xs, n):\n    return xs[len(xs) - n - 1:]\n```\n\n"
                 "Podaj poprawioną wersję kodu w ```python (musi działać dla n=0 i n > len(xs))."),
         max_tokens=450, kind="code",
         test_code="""
def _test():
    assert last_n([1,2,3,4], 2) == [3,4]
    assert last_n([1,2,3], 0) == [], last_n([1,2,3], 0)
    assert last_n([1,2], 5) == [1,2]
    print('PASS')

_test()
""",
         solution="""def last_n(xs, n):
    if n <= 0:
        return []
    return xs[-n:]


def last_n2(xs, n):
    if n <= 0:
        return []
    return xs[max(len(xs) - n, 0):]
""")
]


def fill() -> None:
    register(_T)
