"""en-phrasal — Phrasal verbs

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.english_review import phrasal

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-phrasal", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Phrasal verbs",
        prompt=(
            "Replace the underlined informal phrases with formal single-word equivalents:\n"
            "1) We need to `figure out` the cause. 2) They `put off` the meeting. 3) He `gave up` the project.\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=200,
        evaluator=phrasal,
        expect="1) determine, 2) postponed, 3) abandoned",
    )
]


def fill() -> None:
    register(_T)
