"""rozum-procenty — Zadanie tekstowe (zbiory)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="rozum-procenty", domain="rozumowanie", difficulty=1,
        title="Zadanie tekstowe (zbiory)",
        prompt=(
            "W klasie jest 30 uczniów. 60% uczniów uczy się hiszpańskiego, a jedna trzecia uczniów "
            "uczących się hiszpańskiego uczy się także niemieckiego. Ilu uczniów uczy się obu języków?\n"
            "Format: `Odpowiedź: <liczba> uczniów`."
        ),
        max_tokens=250,
        evaluator=number_is(6),
        expect="6",
    )
]


def fill() -> None:
    register(_T)
