# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-v-transpozycja-a-obrot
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
"""mac-v-transpozycja-a-obrot — Macierze: transpozycja obrotu to obrót odwrotny (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Karta 140 core-v1: ortogonalność, odwrotność przez transpozycję i jedna dalsza własność — po 1/3.
_T_MARK = r'(?:ᵀ|\^\s*\{?\s*t\s*\}?|\^\s*\{?\s*top\s*\}?|\s+transponowan\w*)'
_INV_MARK = r'(?:⁻¹|\^\s*\{?\s*-\s*1\s*\}?|\^\s*\{?\s*\(-1\)\s*\}?)'
_ORTHOGONAL = re.compile(r'(?<!nie )(?<!nie\sjest\s)\bortogonaln\w*|\br(?:\(θ\))?\s*' + _T_MARK + r'\s*[·*]?\s*r(?:\(θ\))?\s*=\s*i\b')
_INVERSE = re.compile(
    r'\br(?:\(θ\))?\s*' + _INV_MARK + r'\s*=\s*r(?:\(θ\))?\s*' + _T_MARK + r'|\br(?:\(θ\))?\s*' + _T_MARK + r'\s*=\s*(?:r\(-θ\)\s*=\s*)?r(?:\(θ\))?\s*' + _INV_MARK + r'|'
    r'\b(?:odwrotn\w*|odwroc\w*|odwracan\w*)[^.;\n]{0,50}?(?:transpo\w*|transponowan\w*)|'
    r'\btranspo\w*[^.;\n]{0,40}?(?:odwrotn\w*|' + _INV_MARK + r')|wystarczy\s+(?:ja\s+|je\s+)?transponowac')
_NOT_INVERSE = re.compile(r'transpo\w*[^.;\n]{0,30}\bnie\s+(?:jest|daje)[^.;\n]{0,20}odwrotn|'
                          r'(?<!nie )(?<!bez )\b(?:trzeba|nalezy|musimy)\b[^.;\n]{0,30}(?:wyznacznik|dopelnie|gauss|eliminacj)|'
                          r'odwrotn\w*[^.;\n]{0,30}\bliczymy\b[^.;\n]{0,30}(?:gauss|eliminacj|dopelnie|wyznacznik)')
_PROPERTY = re.compile(
    r'(?<!nie )\bzachowuj\w*[^.;\n]{0,30}(?:dlugosc|dlugosci|kat|norm|iloczyn\w*\s+skalarn|odleglosc)|'
    r'\b(?:izometri\w*|nie\s+zmienia\s+(?:dlugosc|norm))|'
    r'\bdet\w*\s*(?:r(?:\(θ\))?)?\s*=\s*1\b|\bwyznacznik\w*[^.;\n]{0,25}(?:wynosi|=|rown\w*)\s*(?:\+\s*)?1\b|'
    r'\buwarunkowan\w*[^.;\n]{0,30}(?:wynosi|=|rown\w*)?\s*1\b|\bstabiln\w*\s+numeryczn\w*|\bnumeryczn\w*\s+stabiln\w*|'
    r'\bobrot\w*\s+o\s+-?\s*θ[^.;\n]{0,30}(?:cofa|odwraca|znosi)|\br\(θ\)\s*[·*]?\s*r\(-θ\)\s*=\s*i\b')


def _rotation_transpose(text: str, reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text or '')).casefold().replace('−', '-')
    body = re.sub(r'\\theta\b', 'θ', body).replace('\\top', 'top')
    body = re.sub(r'\\?(?:left|right)\b', '', body)
    orthogonal = bool(_ORTHOGONAL.search(body))
    inverse = bool(_INVERSE.search(body)) and not _NOT_INVERSE.search(body)
    other = bool(_PROPERTY.search(body))
    return (orthogonal + inverse + other) / 3, f'ortogonalna={orthogonal} | odwrotna=transpozycja={inverse} | własność={other}'


_T: list[Task] = [
    Task(key='mac-v-transpozycja-a-obrot', domain='macierze',
             level=5,
             tags=[],
             title='Macierze: transpozycja obrotu to obrót odwrotny (V)',
             prompt='Macierz obrotu o kąt θ po transpozycji obraca o −θ. Jakie własności z tego wynikają i jak tanio odwrócić taką macierz?',
             max_tokens=950,
             evaluator=_rotation_transpose,
             solution='Transpozycja zamienia wiersze z kolumnami. Dla macierzy obrotu R(θ) transponowana R(θ)^T obraca w ODWROTNYM kierunku, czyli o kąt −θ, a to jest dokładnie macierz obrotu o kąt przeciwny: R(θ)^T = R(−θ). Iloczyn R(θ)·R(−θ) to obrót o zero, czyli macierz jednostkowa. Stąd R(θ)^T·R(θ) = I, a to jest definicja macierzy ORTOGONALNEJ. Wniosek: dla macierzy obrotu transpozycja JEST macierzą ODWROTNĄ, więc odwracanie sprowadza się do przepisania elementów — bez wyznacznika i bez dzielenia. To ta sama własność, która czyni obroty numerycznie stabilnymi: nie ma tu wzmocnienia błędów, bo |det R| = 1.',
             expect='Transpozycja zamienia wiersze z kolumnami.')
]


def fill() -> None:
    register(_T)
