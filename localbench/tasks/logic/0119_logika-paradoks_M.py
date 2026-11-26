"""logika-paradoks — Rozpoznanie paradoksu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="logika-paradoks", domain="logika", difficulty=3,
        title="Rozpoznanie paradoksu",
        prompt=(
            "Kreteńczyk mówi: 'Wszyscy Kreteńczycy zawsze kłamią'. Wyjaśnij w 1–2 zdaniach, "
            "na czym polega problem z tym zdaniem, i wskaż jego nazwę."
        ),
        max_tokens=300,
        evaluator=any_group([["epimenides", "epimenid"],
                             ["fałszyw", "falszyw", "nie musi być sprzeczn", "nie musi byc sprzeczn"],
                             ["nie wszyscy", "nie każdy", "nie kazdy", "ktoś", "ktos", "niektór", "niektor"]]),
        expect="Paradoks Epimenidesa: zdanie może być fałszywe, bo ktoś z Kreteńczyków czasem mówi prawdę." ,
    )
]


def fill() -> None:
    register(_T)
