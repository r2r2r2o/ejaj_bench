# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-kombinatoryka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""mat-kombinatoryka — Kombinatoryka

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import RESULT_LABEL, exact_integer_answer

_T: list[Task] = [
    Task(
        key="mat-kombinatoryka", domain="matematyka", level=3,
        title="Kombinatoryka",
        prompt=(
            "Na ile sposobów można wybrać 3 osoby z 10? (kolejność nie ma znaczenia)\n"
            "Podaj tylko liczbę."
        ),
        max_tokens=400,
        evaluator=exact_integer_answer(number_is(120), RESULT_LABEL),
        expect="120",
    )
]


def fill() -> None:
    register(_T)
