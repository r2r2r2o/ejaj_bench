# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-notacja-zbiorow
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""log-notacja-zbiorow — Logika: kwantyfikatory i zbiory

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register


_FIELD = re.compile(r'(?<!\w)(\|\s*A\s*∩\s*B\s*\||A\s*[∩∪∖\\-]\s*B)\s*[:=]', re.I)
_SET = re.compile(r'\{\s*([0-9]{1,9}(?:\s*[,;]\s*[0-9]{1,9})*)\s*\}')
_WANT = {'A∩B': {4, 5, 6}, 'A∪B': set(range(1, 9)), 'A∖B': {1, 2, 3}, '|A∩B|': 3}

def _sets(text: str, _ref: str = '') -> tuple[float, str]:
    """Każda etykieta ma własne, jawnie ograniczone pole zbioru."""
    body = presentation_text(text)
    fields = list(_FIELD.finditer(body))
    if not fields or fields[0].start() != 0:
        return 0.0, 'brak pól zbiorów na początku odpowiedzi'
    actual = {}
    for i, field in enumerate(fields):
        label = re.sub(r'\s+', '', field[1]).upper().replace('\\', '∖').replace('-', '∖')
        if label in actual:
            return 0.0, f'powtórzone pole {label}'
        end = fields[i + 1].start() if i + 1 < len(fields) else len(body)
        value = body[field.end():end].rstrip().removesuffix('.' if i + 1 == len(fields) else ',')
        value = value.removesuffix(';').strip()
        if label == '|A∩B|':
            actual[label] = int(value) if re.fullmatch(r'[0-9]{1,9}', value) else None
        else:
            match = _SET.fullmatch(value)
            actual[label] = {int(n) for n in re.findall(r'[0-9]+', match[1])} if match else None
    correct = [key for key, want in _WANT.items() if actual.get(key) == want]
    score = 1.0 if len(correct) == 4 else min(len(correct) / 4, 0.5)
    return score, f'poprawne pola: {", ".join(correct)}'

_T: list[Task] = [
    Task(key="log-notacja-zbiorow", domain="logika", level=2, lang="pl",
         title="Logika: kwantyfikatory i zbiory",
         prompt=("Zbiór A = {1,2,3,4,5,6}, B = {4,5,6,7,8}. Podaj A∩B, A∪B, A∖B i |A∩B|. "
                 "Format: `A∩B: {...}, A∪B: {...}, A∖B: {...}, |A∩B|: n`."),
         max_tokens=300,
         evaluator=_sets,
         expect="A∩B: {4,5,6}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3}, |A∩B|: 3.")
]


def fill() -> None:
    register(_T)
