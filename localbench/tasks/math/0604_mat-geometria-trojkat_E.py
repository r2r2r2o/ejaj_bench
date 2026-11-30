# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-geometria-trojkat
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=44c8031cb036a735
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-geometria-trojkat — Matematyka: pole trójkąta

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-geometria-trojkat", domain="matematyka", level=2, lang="pl", title="Matematyka: pole trójkąta",
         prompt=("Trójkąt ma boki 13, 14, 15. Ile wynosi jego pole? Format: `Pole: <liczba>`."),
         max_tokens=350,
         evaluator=has_num(84, 1e-6, ["pole", "heron", "84"]),
         expect="Pole: 84 (wzór Herona, p = 21, √(21·8·7·6) = 84).")
]


def fill() -> None:
    register(_T)
