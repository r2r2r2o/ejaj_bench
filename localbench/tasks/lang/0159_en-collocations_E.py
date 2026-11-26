"""en-collocations — Collocations

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-collocations", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Collocations",
        prompt=(
            "Fill in the missing preposition: 1) depend ___ , 2) consist ___ , 3) good ___ maths, 4) interested ___ .\n"
            "Format: `1) ..., 2) ..., 3) ..., 4) ...`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\)\s*on[\s\S]*2\)\s*of[\s\S]*3\)\s*at[\s\S]*4\)\s*in"),
        expect="1) on, 2) of, 3) at, 4) in",
    )
]


def fill() -> None:
    register(_T)
