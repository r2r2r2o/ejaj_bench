# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-dzialania
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""mat-dzialania — Kolejność działań

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import single_answer

_T: list[Task] = [
    Task(
        key="mat-dzialania", domain="matematyka", level=1,
        title="Kolejność działań",
        prompt="Oblicz: 17 * 24 - 3^3 + 128 / 4.\nZakończ linią `Wynik: <liczba>`.",
        max_tokens=300,
        evaluator=single_answer(number_is(413), strict_label=True),
        expect="413",
    )
]


def fill() -> None:
    register(_T)
