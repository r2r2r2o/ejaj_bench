# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-sl-rzad-kolumn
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
# forbidden_in_prompt_sha256=ef2d127de37b942b
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-sl-rzad-kolumn — Macierze: ślad macierzy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import decimal_answer, keep_attributes

_TRACE = re.compile(
    r'(?:\b(?:slad(?:\s+macierzy)?|trace|tr)\b|\\operatorname\{tr\})'
    r'(?:\s*\(\s*a\s*\))?\s*(?:[:=]|\b(?:to|wynosi)\b)'
)


def _trace(text: str, _ref: str = '') -> tuple[float, str]:
    result = decimal_answer(text, _TRACE)
    return float(result == 5), 'oczekiwano śladu 1 + 4 = 5'

_T: list[Task] = [
    Task(key="mat-sl-rzad-kolumn", domain="macierze", level=2, lang="pl",
         title="Macierze: ślad macierzy",
         prompt="Podaj ślad (trace) macierzy [[1, 2], [3, 4]]. Format: `trace = <liczba>`.",
         max_tokens=250,
          evaluator=keep_attributes(_trace, has_num(5, 1e-9, ["trace", "ślad", "slad"])),
         expect="trace = 1 + 4 = 5.")
]


def fill() -> None:
    register(_T)
