# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-suma-gaussa
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":800,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=3f95b1b8a32c2c02
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-suma-gaussa — Matematyka: suma 1..100

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-suma-gaussa", domain="matematyka", level=1, lang="pl", title="Matematyka: suma 1..100",
         prompt=("Ile wynosi suma liczb od 1 do 100 włącznie? Format: `Suma: <liczba>`."),
         max_tokens=200,
         evaluator=has_num(5050, 1e-6, ["suma", "gauss", "100"]),
         expect="Suma: 5050 (100·101/2).")
]


def fill() -> None:
    register(_T)
