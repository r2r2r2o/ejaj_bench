"""rozum-srednia — Średnia ważona

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="rozum-srednia", domain="rozumowanie", difficulty=2,
        title="Średnia ważona",
        prompt=(
            "Student ma oceny: 4 (waga 1), 5 (waga 2), 3 (waga 3). Jaka jest średnia ważona?\n"
            "Podaj wynik z dokładnością do dwóch miejsc po przecinku, w formacie `Wynik: X.XX`."
        ),
        max_tokens=350,
        evaluator=number_is(3.83, tol=0.02),
        expect="3.83",
    )
]


def fill() -> None:
    register(_T)
