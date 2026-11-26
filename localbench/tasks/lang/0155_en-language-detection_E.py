"""en-language-detection — Identify the semantic difference

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.english_review import fewer_less

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-language-detection", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Identify the semantic difference",
        prompt=(
            "Explain the difference between `fewer` and `less` in one sentence, and give one correct example "
            "for each."
        ),
        max_tokens=250,
        evaluator=fewer_less,
        expect="Fewer is used with countable nouns, less with uncountable nouns. Examples: fewer chairs; less water.",
    )
]


def fill() -> None:
    register(_T)
