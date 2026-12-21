# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-pusty-input
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""edge-pusty-input — Edge case: puste wejście i typy

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-pusty-input", domain="kod", level=4, lang="pl", tags=["edge"],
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
    assert avg([1, 2]) == 1.5
    assert avg([0, -2.0, 0, 1]) == -0.25
    assert avg([3.5, 3.5, -1, 2]) == 2.0
    print('PASS')

_test()
""",
         solution="""def avg(nums):
    if not nums:
        return None
    return sum(nums) / len(nums)
""",
         expect="""def avg(nums):
    if not nums:
        return None
    return sum(nums) / len(nums)
""",)
]


def fill() -> None:
    register(_T)
