# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-kolejka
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
"""debug-kolejka — Wyścig/zła kolejność w kodzie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import copy

_T: list[Task] = [
    Task(
        key="debug-kolejka", domain="debug", level=3, lang="pl",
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
        expect="""
def reverse_list(xs):
    out = []
    copy = list(xs)
    while copy:
        out.append(copy.pop())
    return out
""",
    )
]


def fill() -> None:
    register(_T)
