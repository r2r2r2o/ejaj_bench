"""kod-zlozonosc — Wydajny algorytm (złożoność)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="kod-zlozonosc", domain="kod", difficulty=3, lang="pl",
        title="Wydajny algorytm (złożoność)",
        prompt=(
            "Napisz `pair_sum(nums, target)` zwracające True, jeśli w liście istnieje para różnych indeksów "
            "o sumie równej target. Wymaganie: złożoność O(n). Zwróć tylko kod w ```python."
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    assert pair_sum([1, 2, 3], 5) is True
    assert pair_sum([1, 2, 3], 7) is False
    assert pair_sum([2, 2], 4) is True
    assert pair_sum([], 0) is False
    assert pair_sum([1], 2) is False
    # Zdalny obiekt pozwala mierzyć odczyty tam, gdzie działa kod kandydata.
    values = _rpc_tracked_list(list(range(120)))
    assert pair_sum(values, -1) is False
    assert values.reads <= 8 * 120
    # Licz także dodawania/odejmowania elementów po zwykłej kopii listy.
    assert values.ops <= 8 * 120
    print('PASS')

_test()
""",
        solution="""
def pair_sum(nums, target):
    seen = set()
    for n in nums:
        if target - n in seen:
            return True
        seen.add(n)
    return False
""",
        expect="O(n) z set()",
    )
]


def fill() -> None:
    register(_T)
