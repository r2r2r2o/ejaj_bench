# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-confusable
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
"""en-confusable — Confusable words

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."


def _eval_choice(text: str, _ref: str) -> tuple[float, str]:
    body = presentation_text(text).casefold()
    if re.fullmatch(r'1\)\s*affect[ \t]*(?:[,;]|\n)\s*2\)\s*effect\.?', body):
        return 1.0, "both word choices are correct"
    return 0.0, "expected one word choice per numbered blank, with no extra answer"


_T: list[Task] = [
    Task(
        key="en-confusable", domain="angielski", level=2, lang="en", system=EN_SYSTEM,
        title="Confusable words",
        prompt=(
            "Choose the correct word: `affect` or `effect`?\n"
            "1) The rain will ___ our plans. 2) The medicine had a strong ___ on him.\n"
            "Format: `1) ..., 2) ...`."
        ),
        max_tokens=200,
        evaluator=_eval_choice,
        expect="1) affect, 2) effect",
    )
]


def fill() -> None:
    register(_T)
