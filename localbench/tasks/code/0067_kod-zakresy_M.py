# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-zakresy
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
"""kod-zakresy — Scalanie przedziałów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-zakresy", domain="kod", level=3, lang="pl",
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
    assert merge_ranges([[3,6], [0,1], [1,3], [6,6], [6,8], [-3,-2]]) == [[-3,-2], [0,8]]
    assert merge_ranges([[-4.5,-4.5], [2,3], [-4.5,-2.5], [4,5]]) == [[-4.5,-2.5], [2,3], [4,5]]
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
        expect="""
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
    )
]


def fill() -> None:
    register(_T)
