# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-idiom
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""pl-idiom — Znaczenie powiedzenia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-idiom", domain="polski", level=2,
        title="Znaczenie powiedzenia",
        prompt=("Wyjaśnij jednym zdaniem, co znaczy powiedzenie „rzucać grochem o ścianę”."),
        max_tokens=200,
        evaluator=any_group([["bezskuteczni", "na próżno", "bez efektu", "daremnie", "nie przynosi", "bez rezultatu", "marnować"]]),
        expect="mówić/działać bezskutecznie",
    )
]


def fill() -> None:
    register(_T)
