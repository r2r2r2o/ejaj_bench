# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-obrot
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""mat-obrot — Macierze: macierz obrotu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq
from localbench.util import fold_diacritics

_BASE = seq([[0, 1]])
_LABEL = re.compile(r'\bwynik\s*[:=]')
_VECTOR = re.compile(r'[\[(]\s*([-+]?\d+(?:[.,]\d+)?)\s*[,;]\s*([-+]?\d+(?:[.,]\d+)?)\s*[\])]')


def _rotated(text: str, _ref: str = '') -> tuple[float, str]:
    """Pierwszy wektor po ostatniej etykiecie „Wynik:” musi być [0, 1]; alternatywa albo zaprzeczenie przy nim daje 0."""
    body = fold_diacritics(presentation_text(text)).casefold().replace('−', '-')
    labels = list(_LABEL.finditer(body))
    if not labels:
        return 0.0, 'brak etykiety „Wynik:”'
    line = body[labels[-1].end():].split('\n', 1)[0]
    vectors = list(_VECTOR.finditer(line))
    if not vectors:
        return 0.0, 'brak wektora przy „Wynik:”'
    first = vectors[0]
    if re.search(r'\bnie\b', line[:first.start()]):
        return 0.0, 'wektor przy „Wynik:” jest zanegowany'
    if re.search(r'\b(?:lub|albo|or|ewentualnie)\b', line[first.end():]) and len(vectors) > 1:
        return 0.0, 'alternatywny wektor przy „Wynik:”'
    value = tuple(float(v.replace(',', '.')) for v in first.groups())
    if value != (0.0, 1.0):
        return 0.0, f'wynik {list(value)}, oczekiwano [0, 1]'
    return 1.0, 'Wynik: [0, 1]'


for _attr in ('expected_seq', 'expected_seq_flat', 'kind'):  # kontrakt v3 czyta te atrybuty
    setattr(_rotated, _attr, getattr(_BASE, _attr))

_T: list[Task] = [
    Task(key="mat-obrot", domain="macierze", level=2, lang="pl",
         title="Macierze: macierz obrotu",
         prompt=("Zastosuj macierz obrotu o 90° (przeciwnie do ruchu wskazówek zegara): [[0, −1], [1, 0]] "
                 "do wektora [1, 0]. Format: `Wynik: [x, y]`."),
         max_tokens=300,
         evaluator=_rotated,
         expect="Wynik: [0, 1] — wektor (1,0) obraca się w (0,1).")
]


def fill() -> None:
    register(_T)
