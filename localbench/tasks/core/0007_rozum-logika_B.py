"""rozum-logika — Zagadka logiczna (kolejność)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="rozum-logika", domain="rozumowanie", difficulty=1,
        title="Zagadka logiczna (kolejność)",
        prompt=(
            "Ania jest starsza od Bartka. Celina jest starsza od Ani. Dominik jest młodszy od Bartka.\n"
            "Format: `Najstarszy: <imię>, Najmłodszy: <imię>`."
        ),
        max_tokens=200,
        evaluator=any_group([["celina"], ["dominik"]]),
        expect="Celina / Dominik",
    )
]


def fill() -> None:
    register(_T)
