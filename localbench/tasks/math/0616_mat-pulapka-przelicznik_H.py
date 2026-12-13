# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-pulapka-przelicznik
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=ad57366865126e55
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-pulapka-przelicznik — Edge case: jednostki i jednostki czasu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_FIELD = re.compile(r'\bodleglos\w*\s*[:=]\s*(\d[\d\s]*(?:[.,]\d+)?)\s*([a-z]+)?')
_ALTERNATIVE = re.compile(r'^\s*\)?\s*,?\s*(?:lub|albo|czy|ewentualnie|or|/)\s*\d')


def _distance(text: str, _ref: str = '') -> tuple[float, str]:
    """Ostatnie pole `Odległość:` to 100 w metrach, bez alternatywy."""
    body = fold_diacritics(presentation_text(text)).casefold()
    fields = list(_FIELD.finditer(body))
    if not fields:
        return 0.0, 'brak pola `Odległość:`'
    last = fields[-1]
    value = float(re.sub(r'\s', '', last.group(1)).replace(',', '.'))
    unit = last.group(2) or ''
    if _ALTERNATIVE.search(body[last.end():last.end() + 12]):
        return 0.0, 'alternatywa przy polu `Odległość:`'
    if not re.fullmatch(r'm|metr\w*', unit):
        return 0.0, f'jednostka {unit or "brak"} zamiast m'
    if value != 100:
        return 0.0, f'Odległość: {value:g} m zamiast 100 m'
    return 1.0, 'Odległość: 100 m'


# Metadane TaskSpec jak w poprzednim `has_num(100, 0.01, ...)`; ocena ich nie czyta.
_distance.kind = 'numeric'  # type: ignore[attr-defined]
_distance.expected = 100  # type: ignore[attr-defined]
_distance.tolerance = 0.01  # type: ignore[attr-defined]

_T: list[Task] = [
    Task(key="mat-pulapka-przelicznik", domain="matematyka", level=4, lang="pl", tags=["edge"],
         title="Edge case: jednostki i jednostki czasu",
         prompt=("Pociąg jedzie 90 km/h. Ile metrów przejedzie w ciągu 4 sekund? Format: `Odległość: <liczba> m`."),
         max_tokens=350,
         evaluator=_distance,
         expect="100 m (90 km/h = 25 m/s; 25·4 = 100).")
]


def fill() -> None:
    register(_T)
