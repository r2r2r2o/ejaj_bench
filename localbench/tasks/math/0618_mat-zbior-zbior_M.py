# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-zbior-zbior
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=ef2d127de37b942b
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-zbior-zbior — Matematyka: zbiory

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import exact_decimal_result, keep_attributes

_NEITHER = re.compile(r'\b(?:odpowiedz|wynik|liczba\s+osob\s+nieznajacych\s+zadnego)\s*(?:[:=]|wynosi\b|to\b)')

_T: list[Task] = [
    Task(key="mat-zbior-zbior", domain="matematyka", level=3, lang="pl", title="Matematyka: zbiory",
         prompt=("W grupie 30 osób: 18 zna angielski, 15 zna niemiecki, 8 zna oba. Ile osób nie zna żadnego? "
                 "Format: `Odpowiedź: <liczba>`."),
         max_tokens=300,
         evaluator=keep_attributes(
             exact_decimal_result(5, _NEITHER, unit='osob'), has_num(5, 1e-9, ["5", "żadn", "zadn", "inclusion"]),
         ),
         expect="5 (30 − (18 + 15 − 8) = 5).")
]


def fill() -> None:
    register(_T)
