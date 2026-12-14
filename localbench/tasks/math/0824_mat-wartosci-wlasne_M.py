# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-wartosci-wlasne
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
"""mat-wartosci-wlasne — Macierze: wartości własne 2×2

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION, decimal_result
from localbench.util import fold_diacritics

_FIELD = re.compile(r'λ(?:\s*_?\{?([12])\}?)?\s*[:=]\s*')
_LIST = re.compile(r'\b(?:wartosci\s+wlasne|eigenvalues)\s*(?:[:=]|\b(?:to|sa|wynosza)\b)\s*')
_BREAK = re.compile(r'\.(?=\s|$)|[;\n]')


def _eigen(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold().replace(r'\lambda', 'λ')
    body = body.translate(str.maketrans('₁₂', '12')).replace('\\ ', ' ').replace(r'\quad', ' ')
    fields = {}
    values = []
    for part in CORRECTION.split(body):
        labels = list(_FIELD.finditer(part))
        if not labels:
            declaration = list(_LIST.finditer(part))
            if declaration:
                field = _BREAK.split(part[declaration[-1].end():], maxsplit=1)[0]
                tokens = re.split(r',(?=\s)|\s+(?:i|oraz)\s+', field.strip())
                if len(tokens) > 2:
                    return 0.0, 'zadeklarowano więcej niż dwie wartości własne'
                values = [scalar(token) for token in tokens]
            continue
        for i, label in enumerate(labels):
            end = labels[i + 1].start() if i + 1 < len(labels) else len(part)
            field = _BREAK.split(part[label.end():end], maxsplit=1)[0]
            field = re.sub(r'(?:[;,]\s*|\s+(?:i|oraz)\s*)$', '', field.strip())
            if label[1]:
                fields[label[1]] = decimal_result(field)
            else:
                values.append(decimal_result(field))
    declared = [*fields.values(), *values]
    if len(declared) > 2:
        return 0.0, 'zadeklarowano więcej niż dwie wartości własne'
    return len({1, 3}.intersection(declared)) / 2, 'oczekiwano dokładnych wartości 1 i 3'

_T: list[Task] = [
    Task(key="mat-wartosci-wlasne", domain="macierze", level=3, lang="pl",
         title="Macierze: wartości własne 2×2",
         prompt=("Podaj wartości własne macierzy [[2, 1], [1, 2]]. Format: `λ₁ = X, λ₂ = Y`."),
         max_tokens=500,
          evaluator=_eigen,
         expect="λ = 3 i λ = 1 (det(A − λI) = (2−λ)² − 1).")
]


def fill() -> None:
    register(_T)
