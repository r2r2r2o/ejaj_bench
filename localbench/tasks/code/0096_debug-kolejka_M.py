"""debug-kolejka — Wyścig/zła kolejność w kodzie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import copy

_T: list[Task] = [
    Task(
        key="debug-kolejka", domain="debug", difficulty=3, lang="pl",
        python_forbid_names=["reversed"], python_forbid_reverse_slice=True,
        title="Wyścig/zła kolejność w kodzie",
        prompt=(
            "Funkcja ma zwracać elementy w odwrotnej kolejności, ale zwraca tylko część listy i zmienia "
            "oryginał. Napraw ją bez modyfikowania wejścia i bez używania `reversed`/`[::-1]`. "
            "Zwróć kod w ```python.\n\n"
            "```python\n"
            "def reverse_list(xs):\n"
            "    out = []\n"
            "    while xs:\n"
            "        out.append(xs.pop())\n"
            "    return out[:len(out) - 1]\n"
            "```"
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    original = [1, 2, 3]
    assert reverse_list(original) == [3, 2, 1]
    assert original == [1, 2, 3], original
    assert reverse_list([]) == []
    print('PASS')

_test()
""",
        solution="""
def reverse_list(xs):
    out = []
    copy = list(xs)
    while copy:
        out.append(copy.pop())
    return out
""",
        expect="odwrócona kopia",
    )
]


def fill() -> None:
    register(_T)
