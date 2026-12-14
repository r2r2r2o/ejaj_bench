# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-2-plus-2
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""edge-2-plus-2 — Pułapka: wynik dzielenia przez zero i granice

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

# Karta 134 core-v1: każdy wynik z ostatniej etykiety pola (albo łańcucha działania), bez alternatyw.
_FIELDS = (
    (1, re.compile(r'(?<![\d.,/])1\)\s*[:=]?\s*|\bpierwsz\w*(?:\s+wynik\w*)?\s*[:=]\s*|8\s*[÷/:]\s*4\s*[÷/:]\s*2\s*=\s*')),
    (2, re.compile(r'(?<![\d.,/])2\)\s*[:=]?\s*|\bdrug\w*(?:\s+wynik\w*)?\s*[:=]\s*|8\s*[-−–]\s*4\s*[-−–]\s*2\s*=\s*')),
)
_END = re.compile(r'(?<![\d.,/])[12]\)|\bdrug\w*(?:\s+wynik\w*)?\s*[:=]|8\s*[-−–]\s*4|,\s|;|\n|\.(?!\d)')
_NUMBER = re.compile(r'\s*([-+]?\d+(?:[.,]\d+)?(?:\s*/\s*\d+)?)')
_ALT = re.compile(r'\b(?:lub|albo|czy|or|ewentualnie)\b')


def _field(body: str, pattern: re.Pattern) -> str | None:
    """Wartość przy ostatniej etykiecie pola; poprawka („? Nie, 4”, „Poprawka: …”) zastępuje wartość."""
    labels = list(pattern.finditer(body))
    if not labels:
        return None
    rest = body[labels[-1].end():]
    corrections = [c for c in CORRECTION.finditer(rest) if re.search(r'\d', rest[c.end():])]
    if corrections:
        rest = rest[corrections[-1].end():]
    end = _END.search(rest, 1)
    segment = rest[:end.start()] if end else rest
    if _ALT.search(segment):
        return 'alternatywa'
    chain = re.split(r'=', segment)[-1]
    number = _NUMBER.match(chain)
    return re.sub(r'\s', '', number.group(1)) if number else None


def _equals(value: str | None, expected: int) -> bool:
    if not value or not re.fullmatch(r'[-+]?\d+(?:[.,]\d+)?(?:/\d+)?', value):
        return False
    try:
        return Fraction(value.replace(',', '.')) == expected
    except ZeroDivisionError:
        return False


def _left_to_right(text: str) -> tuple[float, str]:
    """1) 8 ÷ 4 ÷ 2 = 1 i 2) 8 − 4 − 2 = 2 (lewostronna łączność), po 0,5."""
    body = fold_diacritics(presentation_text(text or '')).casefold()
    values = {item: _field(body, pattern) for item, pattern in _FIELDS}
    ok = {item: _equals(values[item], item) for item in values}
    return 0.5 * ok[1] + 0.5 * ok[2], f"1)={values[1]} | 2)={values[2]}"


_T: list[Task] = [
    Task(key="edge-2-plus-2", domain="matematyka", level=2, lang="pl", tags=["edge"],
         title="Pułapka: wynik dzielenia przez zero i granice",
         prompt=("Oblicz: 8 ÷ 4 ÷ 2 oraz 8 − 4 − 2. Podaj oba wyniki w kolejności. "
                 "Format: `1) X, 2) Y`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _left_to_right(t),
         expect="1) 1, 2) 2 — dzielenie i odejmowanie są lewostronnie łączne.")
]


def fill() -> None:
    register(_T)
