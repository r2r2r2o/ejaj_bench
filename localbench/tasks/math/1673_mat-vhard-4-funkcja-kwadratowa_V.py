# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-vhard-4-funkcja-kwadratowa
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""mat-vhard-4-funkcja-kwadratowa — Matematyka: wierzchołek i miejsca zerowe

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import ALTERNATIVE, CORRECTION, decimal_field
from localbench.util import fold_diacritics

_FIELDS = re.compile(
    r'(?<!\w)(?:(?P<vertex>y_?(?:w|\{w\})|'
    r'wspolrzedn\w*\s+y(?:\s+wierzcholk\w*)?|wierzcholek\w*\s+(?:ma\s+)?y)|'
    r'(?P<total>suma(?:\s+(?:obu\s+)?miejsc\s+zerowych)?|'
    r'x(?:_?1|_\{1\}|₁)\s*\+\s*x(?:_?2|_\{2\}|₂)))\s*(?:=|:|wynosi\b|to\b)'
)
_NUMBER = r'[+-]?\d+(?:[.,]\d+)?'
_PAIR = re.compile(rf'({_NUMBER})\s*(?:,|;|\bi\b)\s*({_NUMBER})[.!]?')
_BETWEEN_FIELDS = re.compile(r'(?:(?:\\?[,;]|\b(?:i|a|natomiast)\b)\s*)+$')


def _quantity(field: str, expected: int) -> bool:
    if ALTERNATIVE.search(field) or '%' in field:
        return False
    *work, value = field.split('=')
    return scalar(value) == expected and all(
        scalar(part) in (None, expected) for part in work
    )


def _quadratic(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    fields = list(_FIELDS.finditer(body))
    if not fields:
        pair = _PAIR.fullmatch(body)
        if not pair:
            return 0.0, 'brak rozpoznawalnych wartości'
        return (int(scalar(pair[1]) == -8) + int(scalar(pair[2]) == 6)) / 2, 'para w kolejności pytania'

    values = {}
    for i, match in enumerate(fields):
        end = fields[i + 1].start() if i + 1 < len(fields) else len(body)
        tail = body[match.end():end].strip()
        # A labelled correction applies to its own field; an unlabelled one
        # after the final declaration replaces that declaration.
        if i + 1 == len(fields) and (corrections := list(CORRECTION.finditer(tail))):
            tail = tail[corrections[-1].end():]
        field = _BETWEEN_FIELDS.sub('', decimal_field(tail)).strip()
        values[match.lastgroup] = field
    vertex = _quantity(values.get('vertex', ''), -8)
    total = _quantity(values.get('total', ''), 6)
    return (int(vertex) + int(total)) / 2, f'współrzędna y: {vertex}; suma: {total}'

_T: list[Task] = [
    Task(key="mat-vhard-4-funkcja-kwadratowa", domain="matematyka", level=5,
             title="Matematyka: wierzchołek i miejsca zerowe",
             prompt=("Dana jest funkcja f(x) = 2x² − 12x + 10. Podaj y-ową współrzędną wierzchołka "
                     "paraboli (y_w) oraz sumę obu miejsc zerowych. Napisz obie liczby."),
             max_tokens=800,
             evaluator=_quadratic,
             expect="y_w = −8, suma miejsc zerowych = 6. Wierzchołek: x_w = 12/4 = 3, "
                    "f(3) = 18 − 36 + 10 = −8. Miejsca zerowe: x² − 6x + 5 = 0 → x=1, x=5, suma 6.",
             solution="x_w = −b/(2a) = 12/4 = 3, więc y_w = f(3) = 2·9 − 36 + 10 = −8. "
                      "Miejsca zerowe: 2x² − 12x + 10 = 0 → x² − 6x + 5 = 0 → (x−1)(x−5) = 0, "
                      "więc x = 1 i x = 5. Suma = 6.")
]


def fill() -> None:
    register(_T)
