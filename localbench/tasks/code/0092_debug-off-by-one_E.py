"""debug-off-by-one — Błąd off-by-one w pętli

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="debug-off-by-one", domain="debug", difficulty=2, lang="pl",
        title="Błąd off-by-one w pętli",
        prompt=(
            "Funkcja ma zwracać sumę elementów listy, ale gubi ostatni element albo rzuca IndexError. "
            "Napraw ją, zwracając całą funkcję w bloku ```python.\n\n"
            "```python\n"
            "def total(xs):\n"
            "    s = 0\n"
            "    for i in range(len(xs) - 1):\n"
            "        s += xs[i]\n"
            "    return s\n"
            "```"
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert total([1, 2, 3]) == 6
    assert total([]) == 0
    assert total([5]) == 5
    assert total([-1, 1]) == 0
    print('PASS')

_test()
""",
        solution="""
def total(xs):
    s = 0
    for x in xs:
        s += x
    return s
""",
        expect="poprawna suma",
    )
]


def fill() -> None:
    register(_T)
