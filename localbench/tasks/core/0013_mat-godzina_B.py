"""mat-godzina — Arytmetyka czasu

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="mat-godzina", domain="matematyka", difficulty=1,
        title="Arytmetyka czasu",
        prompt=(
            "Pociąg wyjeżdża o 14:45 i jedzie 2 godziny 50 minut. O której godzinie przyjeżdża?\n"
            "Podaj samą godzinę w formacie 24-godzinnym, np. `12:00`."
        ),
        max_tokens=150,
        evaluator=matches(r"\b(17[:. ]?35)\b"),
        expect="17:35",
    )
]


def fill() -> None:
    register(_T)
