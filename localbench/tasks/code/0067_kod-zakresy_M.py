"""kod-zakresy — Scalanie przedziałów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-zakresy", domain="kod", difficulty=3, lang="pl",
        title="Scalanie przedziałów",
        prompt=(
            "Napisz `merge_ranges(ranges)` scalające nachodzące i stykające się przedziały domknięte "
            "podane jako listy `[start, end]`. Wynik posortowany.\n" + PY_ONLY
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    assert merge_ranges([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    assert merge_ranges([[1,4],[4,5]]) == [[1,5]]
    assert merge_ranges([]) == []
    assert merge_ranges([[5,6],[1,2]]) == [[1,2],[5,6]]
    assert merge_ranges([[1,10],[2,3]]) == [[1,10]]
    print('PASS')

_test()
""",
        solution="""
def merge_ranges(ranges):
    if not ranges:
        return []
    ranges = sorted(ranges)
    out = [list(ranges[0])]
    for start, end in ranges[1:]:
        if start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out
""",
        expect="3 przedziały",
    )
]


def fill() -> None:
    register(_T)
