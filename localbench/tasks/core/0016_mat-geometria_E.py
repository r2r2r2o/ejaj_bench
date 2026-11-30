# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-geometria
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""mat-geometria — Geometria: pole i obwód

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="mat-geometria", domain="matematyka", level=2,
        title="Geometria: pole i obwód",
        prompt=(
            "Prostokąt ma przekątną 13 cm i jeden bok 5 cm. Podaj pole i obwód.\n"
            "Format: `Pole=<liczba> cm2, Obwód=<liczba> cm`."
        ),
        max_tokens=500,
        evaluator=any_group([["pole=60"], ["obwod=34", "obwód=34"]]),
        expect="Pole=60 cm2, Obwód=34 cm.",
    )
]


def fill() -> None:
    register(_T)
