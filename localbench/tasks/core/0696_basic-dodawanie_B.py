# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-dodawanie
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":600,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=44cb730c420480a0
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""basic-dodawanie — Matematyka: dodawanie

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import RESULT_LABEL, decimal_answer, keep_attributes
from localbench.util import fold_diacritics

_REVISED = re.compile(r'\bnie\s+(?:jest\s+)?[+-]?\d+(?:[.,]\d+)?\s*,?\s*(?:lecz|tylko)\s+')
_NOT_WRONG = re.compile(
    r'\s*([+-]?\d+(?:[.,]\d+)?)\s+nie\s+jest\s+(?:wynikiem\s+)?'
    r'(?:bledn\w*|bledem|zl\w*|niepoprawn\w*|falszyw\w*)(?:\s+wynikiem)?\.?\s*'
)
_WRONG_LABEL = re.compile(r'\b(?:bledn\w*|niepoprawn\w*)\s+(?:wynik|odpowiedz)\b')


def _addition(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    body = _WRONG_LABEL.sub('odrzucona wartosc', body)
    if revised := _REVISED.search(body):
        body = 'Wynik: ' + body[revised.end():]
    elif asserted := _NOT_WRONG.fullmatch(body):
        body = asserted[1]
    return float(decimal_answer(body, RESULT_LABEL) == 43), 'oczekiwano wyniku 43'

_T: list[Task] = [
    Task(key="basic-dodawanie", domain="matematyka", level=1, lang="pl", title="Matematyka: dodawanie",
         prompt="Ile to 17 + 26? Format: `Wynik: <liczba>`.",
          max_tokens=150, evaluator=keep_attributes(_addition, has_num(43, 1e-9, ["wynik", "43"])),
          expect="Wynik: 43.")
]


def fill() -> None:
    register(_T)
