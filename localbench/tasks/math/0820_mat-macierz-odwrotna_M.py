# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-macierz-odwrotna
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
"""mat-macierz-odwrotna — Macierze: macierz odwrotna 2×2

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.tasks import Task, register
from localbench.tasks._internal.matrix_answer import matrix_answer

_INVERSE = re.compile(
    r'\b(?:a\s*(?:⁻¹|\^\s*\{?\s*-1\s*\}?)|macierz\s+odwrotna)\s*[:=]'
)
_EXPECTED = (Fraction(3, 5), Fraction(-7, 10), Fraction(-1, 5), Fraction(2, 5))


def _inverse(text: str, _ref: str = '') -> tuple[float, str]:
    result = matrix_answer(text, _INVERSE, allow_bare=True)
    return float(result == _EXPECTED), 'oczekiwano macierzy odwrotnej 1/10 · [[6, -7], [-2, 4]]'

_T: list[Task] = [
    Task(key="mat-macierz-odwrotna", domain="macierze", level=3, lang="pl",
         title="Macierze: macierz odwrotna 2×2",
         prompt=("Oblicz macierz odwrotną do [[4, 7], [2, 6]]. Format: `A⁻¹ = [[a, b], [c, d]]`."),
         max_tokens=500,
          evaluator=_inverse,
         expect="A⁻¹ = [[0,6, −0,7], [−0,2, 0,4]] — to 1/10 · [[6, −7], [−2, 4]].")
]


def fill() -> None:
    register(_T)
