# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-mnozenie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""mat-mnozenie — Macierze: mnożenie 2×2

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.tasks._internal.matrix_answer import matrix_answer

_PRODUCT = re.compile(r'\ba\s*[·×*]?\s*b\s*=')
_REVERSE = re.compile(r'\bb\s*[·×*]?\s*a\s*=')


def _multiply(text: str, _ref: str = '') -> tuple[float, str]:
    result = matrix_answer(text, _PRODUCT, other_labels=_REVERSE)
    return float(result == (19, 22, 43, 50)), 'oczekiwano A·B = [[19, 22], [43, 50]]'

_T: list[Task] = [
    Task(key="mat-mnozenie", domain="macierze", level=2, lang="pl",
         title="Macierze: mnożenie 2×2",
         prompt=("Pomnóż macierze A = [[1, 2], [3, 4]] i B = [[5, 6], [7, 8]] (A·B). "
                 "Format: `A·B = [[a, b], [c, d]]`."),
         max_tokens=350,
          evaluator=_multiply,
         expect="A·B = [[19, 22], [43, 50]].")
]


def fill() -> None:
    register(_T)
