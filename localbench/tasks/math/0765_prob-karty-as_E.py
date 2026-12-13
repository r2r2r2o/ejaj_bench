# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-karty-as
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""prob-karty-as — Prawdopodobieństwo: co najmniej jeden as

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set
from localbench.util import fold_diacritics

_BASE = prob_set([1 - 1128 / 1326], ["33/221"])
_EXACT = Fraction(33, 221)
_LABEL = re.compile(r'(?m)\bp\s*(?P<cond>\([^)\n]{0,40}\))?\s*(?:=|≈)')
_VALUE = re.compile(r'\s*(\d+)\s*/\s*(\d+)(?![\d/,.])|\s*(\d+(?:[.,]\d+)?)\s*(%?)')
_FINAL = re.compile(r'\b(?:wynik|odpowiedz|odp|answer)\s*[:=]')
_ALTERNATIVE = re.compile(r'\b(?:lub|albo|czy|or|ewentualnie)\b')


def _value(segment: str) -> Fraction | None:
    """Prosty wynik na początku członu łańcucha: ułamek, liczba dziesiętna albo procent."""
    match = _VALUE.match(segment)
    if not match or re.match(r'\s*[-−+*·×(]|\s*\d+\s*[-−+*·×]', segment):
        return None
    if match.group(1):
        return Fraction(int(match.group(1)), int(match.group(2))) if int(match.group(2)) else None
    value = Fraction(match.group(3).replace(',', '.'))
    return value / 100 if match.group(4) else value


def _close(value: Fraction) -> bool:
    if value == _EXACT:
        return True
    # Przybliżenie dziesiętne: co najmniej trzy miejsca (0,149) albo 14,9%.
    return abs(float(value) - float(_EXACT)) < 5e-4


def _at_least_one_ace(text: str, _ref: str = '') -> tuple[float, str]:
    """Wynik przy ostatniej etykiecie `P =`; każdy prosty człon jej łańcucha musi dać 33/221.

    Bez `P =` decyduje ostatnie „Wynik:”/„Odpowiedź:”, potem `P(zdarzenie) =`, a w końcu sama
    odpowiedź, jeśli jest tylko liczbą. `P(brak asa) =` nie przesłania etykiety z polecenia."""
    body = fold_diacritics(presentation_text(text)).casefold().replace('−', '-')
    labels = ([m for m in _LABEL.finditer(body) if not m.group('cond')] or list(_FINAL.finditer(body))
              or list(_LABEL.finditer(body)))
    if labels:
        line = body[labels[-1].end():].split('\n', 1)[0]
    elif '\n' not in body.strip():
        line = body
    else:
        return 0.0, 'brak etykiety `P =`'
    line = re.split(r'\.(?!\d)', line, maxsplit=1)[0]
    if _ALTERNATIVE.search(line):
        return 0.0, 'alternatywny wynik przy etykiecie `P =`'
    values = [v for v in map(_value, re.split(r'=|≈|~', line)) if v is not None]
    if not values:
        return 0.0, 'brak wyniku przy etykiecie `P =`'
    if not all(_close(v) for v in values):
        return 0.0, f'wynik przy `P =`: {values[-1]}, oczekiwano 33/221'
    return 1.0, 'P = 33/221'


# register() i v3 czytają atrybuty dotychczasowego evaluatora.
_at_least_one_ace.expected_values = _BASE.expected_values  # type: ignore[attr-defined]
_at_least_one_ace.kind = _BASE.kind  # type: ignore[attr-defined]

_T: list[Task] = [
    Task(key="prob-karty-as", domain="prawdopodobienstwo", level=2, lang="pl",
         title="Prawdopodobieństwo: co najmniej jeden as",
         prompt=("Losujesz 2 karty z talii 52 bez zwracania. Ile wynosi prawdopodobieństwo, że masz co "
                 "najmniej jednego asa? Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=_at_least_one_ace,
         expect="P = 33/221 ≈ 0,1493 — liczone z dopełnienia: 1 − C(48,2)/C(52,2) = 1 − 1128/1326.")
]


def fill() -> None:
    register(_T)
