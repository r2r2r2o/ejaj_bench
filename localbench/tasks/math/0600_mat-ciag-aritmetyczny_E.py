# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-ciag-aritmetyczny
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=9400f1b21cb527d7
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-ciag-aritmetyczny — Matematyka: ciąg arytmetyczny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import exact_decimal_result, keep_attributes

_FIFTH = re.compile(r'(?<!\w)a(?:_?\{5\}|_?5|₅)\s*[:=]')

_T: list[Task] = [
    Task(key="mat-ciag-aritmetyczny", domain="matematyka", level=2, lang="pl", title="Matematyka: ciąg arytmetyczny",
         prompt=("W ciągu arytmetycznym a1 = 3, a10 = 39. Ile wynosi a5? Format: `a5: <liczba>`."),
         max_tokens=250,
         evaluator=keep_attributes(exact_decimal_result(19, _FIFTH), has_num(19, 1e-6, ["a5", "arytm"])),
         expect="a5: 19 (r = 4, a5 = 3 + 4·4 = 19).")
]


def fill() -> None:
    register(_T)
