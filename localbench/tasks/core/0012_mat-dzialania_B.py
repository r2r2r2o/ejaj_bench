"""mat-dzialania — Kolejność działań

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="mat-dzialania", domain="matematyka", difficulty=1,
        title="Kolejność działań",
        prompt="Oblicz: 17 * 24 - 3^3 + 128 / 4.\nZakończ linią `Wynik: <liczba>`.",
        max_tokens=300,
        evaluator=number_is(413),
        expect="413",
    )
]


def fill() -> None:
    register(_T)
