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
        key="en-grammar-tense", domain="angielski", difficulty=1, lang="en", system=EN_SYSTEM,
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
