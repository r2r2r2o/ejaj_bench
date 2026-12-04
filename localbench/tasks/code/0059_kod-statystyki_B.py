# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-statystyki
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
"""kod-statystyki — Statystyki z przypadkami brzegowymi

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-statystyki", domain="kod", level=1, lang="pl",
        python_forbid_names=["statistics"],
        python_require_single_block=True,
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
        expect="""
def stats(nums):
    if not nums:
        return None
    return {'min': min(nums), 'max': max(nums), 'mean': round(sum(nums) / len(nums), 2)}
""",
    )
]


def fill() -> None:
    register(_T)
