# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-rownanie-liniowe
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
# forbidden_in_prompt_sha256=e629fa6598d73276
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-rownanie-liniowe — Matematyka: równanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import CORRECTION, decimal_field, keep_attributes
from localbench.util import fold_diacritics

_X = re.compile(r'(?<!\w)x\s*[:=]\s*')
_PARENTHESES = re.compile(r'\((?:[^()]|\([^()]*\))*\)')


def _solution(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    outside_notes = _PARENTHESES.sub(lambda match: ' ' * len(match[0]), body)
    labels = list(_X.finditer(outside_notes))
    if not labels:
        return float(scalar(body.removesuffix('.')) == 15), 'oczekiwano rozwiązania x = 15'
    field = body[labels[-1].end():]
    corrections = list(CORRECTION.finditer(field))
    if corrections:
        field = field[corrections[-1].end():].lstrip()
    field = decimal_field(field)
    field = re.sub(r'\s+\((?!(?:to\s+)?(?:blad|bledn\w*|niepoprawn\w*)\b)[^()]*\)\s*$', '', field)
    value = None if '%' in field else scalar(field)
    return float(value == 15), 'oczekiwano rozwiązania x = 15'

_T: list[Task] = [
    Task(key="mat-rownanie-liniowe", domain="matematyka", level=2, lang="pl", title="Matematyka: równanie",
         prompt=("Rozwiąż: 3(x − 2) = 2(x + 5) − 1. Podaj x. Format: `x = <liczba>`."),
         max_tokens=250,
          evaluator=keep_attributes(_solution, has_num(15, 1e-9, ["x", "15"])),
         expect="x = 15 (3x − 6 = 2x + 9 → x = 15).")
]


def fill() -> None:
    register(_T)
