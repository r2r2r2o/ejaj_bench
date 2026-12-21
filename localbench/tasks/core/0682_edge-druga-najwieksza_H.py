# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-druga-najwieksza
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
"""edge-druga-najwieksza — Edge case: druga największa liczba

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-druga-najwieksza", domain="kod", level=4, lang="pl", tags=["edge"],
         python_forbid_names=["sorted", "sort"],
         title="Edge case: druga największa liczba",
         prompt=("Napisz funkcję `second_max(xs)`, która zwraca drugą największą **różną** wartość albo `None`, "
                 "gdy nie istnieje. Musi działać w O(n) i nie sortować.\nZwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert second_max([3, 1, 4, 4, 2]) == 3, second_max([3, 1, 4, 4, 2])
    assert second_max([5, 5]) is None
    assert second_max([]) is None
    assert second_max([1]) is None
    assert second_max([-1, -3, -2]) == -2
    assert second_max([10, 20]) == 10
    assert second_max([9, 7, 7, 8, 8, 9]) == 8
    assert second_max([-4.5, -4.5, -1.25, -2.0, -1.25]) == -2.0
    values = list(range(1_000, 0, -1)) + [1_000, 999]
    assert second_max(values) == 999
    print('PASS')

_test()
""",
         solution="""def second_max(xs):
    m1 = m2 = None
    for x in xs:
        if m1 is None or x > m1:
            m1, m2 = x, m1
        elif x != m1 and (m2 is None or x > m2):
            m2 = x
    return m2
""",
         expect="""def second_max(xs):
    m1 = m2 = None
    for x in xs:
        if m1 is None or x > m1:
            m1, m2 = x, m1
        elif x != m1 and (m2 is None or x > m2):
            m2 = x
    return m2
""",)
]


def fill() -> None:
    register(_T)
