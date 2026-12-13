# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-zlozonosc
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""kod-zlozonosc — Wydajny algorytm (złożoność)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="kod-zlozonosc", domain="kod", level=3, lang="pl",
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
    # Para nie musi sąsiadować; jeden indeks nie tworzy pary; liczby i cel ujemne.
    assert pair_sum([1, 5, 2], 3) is True
    assert pair_sum([5, 1, 9, 4], 9) is True
    assert pair_sum([3], 6) is False
    assert pair_sum([3, 4], 6) is False
    assert pair_sum([0], 0) is False
    assert pair_sum([0, 0], 0) is True
    assert pair_sum([-3, 8, 10], 5) is True
    assert pair_sum([-1, -2, 7], -3) is True
    assert pair_sum([4, 6, 1], 2) is False
    far = _rpc_tracked_list(list(range(120)))
    assert pair_sum(far, 118) is True
    assert far.reads <= 8 * 120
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
        expect="""
def pair_sum(nums, target):
    seen = set()
    for n in nums:
        if target - n in seen:
            return True
        seen.add(n)
    return False
""",
    )
]


def fill() -> None:
    register(_T)
