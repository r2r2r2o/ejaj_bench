"""mat-kombinatoryka — Kombinatoryka

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="mat-kombinatoryka", domain="matematyka", difficulty=3,
        title="Kombinatoryka",
        prompt=(
            "Na ile sposobów można wybrać 3 osoby z 10? (kolejność nie ma znaczenia)\n"
            "Podaj tylko liczbę."
        ),
        max_tokens=400,
        evaluator=number_is(120),
        expect="120",
    )
]


def fill() -> None:
    register(_T)
