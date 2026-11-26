"""mat-ciagi — Suma ciągu arytmetycznego

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="mat-ciagi", domain="matematyka", difficulty=2,
        title="Suma ciągu arytmetycznego",
        prompt="Ile wynosi suma liczb od 1 do 100 włącznie? Podaj tylko liczbę.",
        max_tokens=250,
        evaluator=number_is(5050),
        expect="5050",
    )
]


def fill() -> None:
    register(_T)
