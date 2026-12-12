# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-off-by-one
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
"""debug-off-by-one — Błąd off-by-one w pętli

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="debug-off-by-one", domain="debug", level=2, lang="pl",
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
    assert total([3, -2, 3, 0, 3, -4]) == 3
    assert total([0.25, 1.5, -0.5, 0.125]) == 1.375
    assert total([2**54, -3, 7]) == 2**54 + 4
    assert total([0, 0, -7, 0]) == -7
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
        expect="""
def total(xs):
    s = 0
    for x in xs:
        s += x
    return s
""",
    )
]


def fill() -> None:
    register(_T)
