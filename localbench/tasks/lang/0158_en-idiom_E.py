"""en-idiom — Idiom comprehension

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.english_review import idiom

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-idiom", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Idiom comprehension",
        prompt=(
            "Explain what `to bite the bullet` means in one sentence and use it in a work-related example."
        ),
        max_tokens=250,
        evaluator=idiom,
        expect="To bite the bullet means to face an unpleasant task. At work, our team bit the bullet and told the client about the delay.",
    )
]


def fill() -> None:
    register(_T)
