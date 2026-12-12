# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-cloze
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""en-cloze — Cloze: choose the best word

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_GAP = re.compile(r'(?:\A|,)\s*([12])\)\s*')


def _cloze(text: str, _ref: str = '') -> tuple[float, str]:
    body = presentation_text(text)
    positions = list(_GAP.finditer(body))
    choices: dict[str, list[str]] = {'1': [], '2': []}
    for index, match in enumerate(positions):
        end = positions[index + 1].start() if index + 1 < len(positions) else len(body)
        choices[match[1]].append(body[match.end():end].strip())
    first = choices['1'] == ['because of']
    second = choices['2'] == ['even though']
    if first and second and positions[0][1] == '2':
        return 0.5, 'correct choices, reversed field order'
    return (first + second) / 2, f'gap 1: {first}; gap 2: {second}'


_T: list[Task] = [
    Task(
        key="en-cloze", domain="angielski", level=2, lang="en", system=EN_SYSTEM,
        title="Cloze: choose the best word",
        prompt=(
            "Choose the best word for each gap (one option per gap, exact form):\n"
            "\"The proposal was rejected ___ the lack of budget, ___ the team had worked on it for months.\"\n"
            "Options for gap 1: because of / despite / although\n"
            "Options for gap 2: even though / because / so\n"
            "Format: `1) ..., 2) ...`."
        ),
        max_tokens=200,
        evaluator=_cloze,
        expect="1) because of, 2) even though",
    )
]


def fill() -> None:
    register(_T)
