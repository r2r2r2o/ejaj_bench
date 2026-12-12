# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-mnozenie-nieprzemienne
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""mat-mnozenie-nieprzemienne — Macierze: mnożenie nie jest przemienne

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register


_LABEL = re.compile(r'\b(a)\s*[·×*]?\s*b\s*=|\b(b)\s*[·×*]?\s*a\s*=', re.I)
_NUMBER = r'([+-]?\d{1,40}(?:\.\d{1,40})?)'
_ROW = rf'\[\s*{_NUMBER}\s*,\s*{_NUMBER}\s*\]'
_MATRIX = rf'\[\s*{_ROW}\s*,\s*{_ROW}\s*\]'
_RESULT = re.compile(
    rf'\s*(?:(?:{_MATRIX})\s*[·×*]\s*(?:{_MATRIX})\s*=\s*)?{_MATRIX}'
    r'(?!\s*(?:lub\b|albo\b|czy\b|[=×*·+\-\[]))', re.I,
)


def _both_products(text: str, _ref: str = '') -> tuple[float, str]:
    body = presentation_text(text).replace(r'\cdot', '·').replace(r'\times', '×')
    labels = list(_LABEL.finditer(body))
    products: dict[str, set] = {'a': set(), 'b': set()}
    for index, label in enumerate(labels):
        end = labels[index + 1].start() if index + 1 < len(labels) else len(body)
        match = _RESULT.match(body[label.end():end])
        values = tuple(scalar(value) for value in match.groups()[-4:]) if match else None
        products[(label[1] or label[2]).lower()].add(values)
    ab = products['a'] == {(2, 1, 4, 3)}
    ba = products['b'] == {(3, 4, 1, 2)}
    return (ab + ba) / 2, f'iloczyn A·B: {ab}; iloczyn B·A: {ba}'

_T: list[Task] = [
    Task(key="mat-mnozenie-nieprzemienne", domain="macierze", level=4, lang="pl", tags=["edge"],
         title="Macierze: mnożenie nie jest przemienne",
         prompt=("A = [[1, 2], [3, 4]], B = [[0, 1], [1, 0]]. Podaj A·B oraz B·A. "
                 "Format: `A·B = [[..],[..]], B·A = [[..],[..]]`."),
         max_tokens=350,
          evaluator=_both_products,
         expect="A·B = [[2, 1], [4, 3]], B·A = [[3, 4], [1, 2]] — iloczyn macierzy nie jest przemienny.")
]


def fill() -> None:
    register(_T)
