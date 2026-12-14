# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-ulamek
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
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
"""basic-ulamek — Matematyka: ułamek

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import agreed, labelled_values, normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

_ADDITION = re.compile(r'\s*(\d{1,40}\s*/\s*\d{1,40})\s*\+\s*(\d{1,40}\s*/\s*\d{1,40})\s*')


def _reduced_sum(field: str) -> Fraction | None:
    parts = field.split('=')
    result = scalar(parts[-1], reduced_fraction=True)
    if len(parts) == 1:
        return result
    if len(parts) != 2 or not (calculation := _ADDITION.fullmatch(parts[0])):
        return None
    left, right = map(scalar, calculation.groups())
    return result if left is not None and right is not None and left + right == result else None


def _fraction(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():].lstrip()
        if not re.match(r'wynik\s*:', body):
            body = 'Wynik: ' + body
    values = labelled_values(body, ('wynik',)).get('wynik', [])
    value = agreed(values, _reduced_sum)
    return float(value == Fraction(7, 8)), 'ułamek nieskracalny w polu Wynik'

_T: list[Task] = [
    Task(key="basic-ulamek", domain="matematyka", level=1, lang="pl", title="Matematyka: ułamek",
         prompt="Ile to 3/4 + 1/8? Podaj ułamek nieskracalny. Format: `Wynik: <ułamek>`.",
         max_tokens=150, evaluator=_fraction, expect="Wynik: 7/8.")
]


def fill() -> None:
    register(_T)
