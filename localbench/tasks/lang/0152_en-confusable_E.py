"""en-confusable — Confusable words

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-confusable", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Confusable words",
        prompt=(
            "Choose the correct word: `affect` or `effect`?\n"
            "1) The rain will ___ our plans. 2) The medicine had a strong ___ on him.\n"
            "Format: `1) ..., 2) ...`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\)\s*affect[\s\S]*2\)\s*effect"),
        expect="1) affect, 2) effect",
    )
]


def fill() -> None:
    register(_T)
