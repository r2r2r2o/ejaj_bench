# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-sortowanie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""basic-sortowanie — Logika: uporządkuj liczby

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_EXPECTED = [2, 3, 7, 9, 14]
_DECLARATION = re.compile(r'\b(?:kolejnosc|rosnaco)\s*[:=]\s*'
                          r'(-?\d+(?:\s*(?:,|;|<|->|→|\s)\s*-?\d+)*)(?=([^\n]{0,40}))')
_REJECTED = re.compile(r'^\W*(?:(?:lub|albo|czy|or)\b|(?:jest|to)\s+(?:bledn|zl|niepoprawn)|nie\b)')


def _order(text: str, _ref: str = '') -> tuple[float, str]:
    """Każda deklaracja `Kolejność:` musi być dokładnie 2, 3, 7, 9, 14, bez alternatyw."""
    body = fold_diacritics(presentation_text(text)).casefold()
    declared = []
    for match in _DECLARATION.finditer(body):
        rejected = _REJECTED.search(match[2])
        declared.append(None if rejected else [int(n) for n in re.findall(r'-?\d+', match[1])])
    ok = bool(declared) and all(seq == _EXPECTED for seq in declared)
    return float(ok), f'oczekiwano {_EXPECTED}, zadeklarowano {declared}'

_T: list[Task] = [
    Task(key="basic-sortowanie", domain="logika", level=1, lang="pl", title="Logika: uporządkuj liczby",
         prompt="Uporządkuj rosnąco: 9, 2, 14, 7, 3. Format: `Kolejność: A, B, C, D, E`.",
         max_tokens=150, evaluator=_order,
         expect="Kolejność: 2, 3, 7, 9, 14.")
]


def fill() -> None:
    register(_T)
