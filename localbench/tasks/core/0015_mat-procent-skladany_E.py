"""mat-procent-skladany — Procent składany

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="mat-procent-skladany", domain="matematyka", difficulty=2,
        title="Procent składany",
        prompt=(
            "Lokata 10 000 zł na 5% rocznie, kapitalizacja roczna, na 3 lata. Ile będzie na koncie?\n"
            "Podaj kwotę w złotych z dokładnością do 2 miejsc po przecinku."
        ),
        max_tokens=400,
        evaluator=number_is(11576.25, tol=0.0049),
        expect="11576.25",
    )
]


def fill() -> None:
    register(_T)
