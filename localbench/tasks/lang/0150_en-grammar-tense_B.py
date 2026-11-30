# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-grammar-tense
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""en-grammar-tense — Verb tense correction

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.english_review import tense
import time

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-grammar-tense", domain="angielski", level=1, lang="en", system=EN_SYSTEM,
        title="Verb tense correction",
        prompt=(
            "Correct the sentence and state the rule in one line.\n"
            "Sentence: `She have went to the store yesterday.`\n"
            "Format: first line = corrected sentence, second line starting with `Rule:` ."
        ),
        max_tokens=200,
        evaluator=tense,
        expect="She went to the store yesterday.\nRule: Use the past simple for a finished action at a specified past time.",
    )
]


def fill() -> None:
    register(_T)
