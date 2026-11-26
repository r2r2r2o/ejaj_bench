"""kod-statystyki — Statystyki z przypadkami brzegowymi

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-statystyki", domain="kod", difficulty=1, lang="pl",
        python_forbid_names=["statistics"],
        title="Statystyki z przypadkami brzegowymi",
        prompt=(
            "Napisz `stats(nums)` zwracające `{'min','max','mean'}` — mean zaokrąglona do 2 miejsc, "
            "dla pustej listy `None`. Bez modułu `statistics`.\n" + PY_ONLY
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert stats([]) is None
    assert stats([4]) == {'min': 4, 'max': 4, 'mean': 4.0}
    r = stats([5, 1, 4, 2, 3]); assert r['min'] == 1 and r['max'] == 5 and abs(r['mean'] - 3.0) < 1e-9
    assert abs(stats([1, 2, 2])['mean'] - 1.67) < 1e-9
    print('PASS')

_test()
""",
        solution="""
def stats(nums):
    if not nums:
        return None
    return {'min': min(nums), 'max': max(nums), 'mean': round(sum(nums) / len(nums), 2)}
""",
        expect="min/max/mean + None",
    )
]


def fill() -> None:
    register(_T)
