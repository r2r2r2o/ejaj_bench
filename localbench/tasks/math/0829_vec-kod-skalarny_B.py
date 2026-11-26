"""vec-kod-skalarny — Wektory: iloczyn skalarny (kod, banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="vec-kod-skalarny", domain="wektory", difficulty=1, lang="pl",
         title="Wektory: iloczyn skalarny (kod, banalne)",
         prompt=("Napisz `dot(a, b)`, która zwraca iloczyn skalarny dwóch wektorów (list liczb) i rzuca "
                 "`ValueError`, gdy długości się różnią. Zwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert dot([1, 2, 3], [4, 5, 6]) == 32
    assert dot([], []) == 0
    try:
        dot([1, 2], [1])
    except ValueError:
        pass
    else:
        raise AssertionError('brak ValueError')
    for a, b in [([1], [1, 2]), ([], [1]), ([1], [])]:
        try:
            dot(a, b)
        except ValueError:
            pass
        else:
            raise AssertionError('brak ValueError dla nierównych długości')
    print('PASS')

_test()
""",
         solution="""
def dot(a, b):
    if len(a) != len(b):
        raise ValueError('różne długości')
    return sum(x * y for x, y in zip(a, b))
""")
]


def fill() -> None:
    register(_T)
