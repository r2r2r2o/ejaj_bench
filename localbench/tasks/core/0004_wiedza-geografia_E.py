"""wiedza-geografia — Geografia: rzeki i szczyty

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-geografia", domain="wiedza", difficulty=2,
        title="Geografia: rzeki i szczyty",
        prompt=(
            "Podaj: (1) najdłuższą rzekę Polski, (2) najwyższy szczyt Polski, (3) największe jezioro w Polsce.\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=200,
        evaluator=any_group([["wisła", "wisla"], ["rysy"], ["śniardwy", "sniardwy"]]),
        expect="Wisła / Rysy / Śniardwy",
    )
]


def fill() -> None:
    register(_T)
