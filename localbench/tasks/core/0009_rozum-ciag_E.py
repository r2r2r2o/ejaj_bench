"""rozum-ciag — Wykrycie reguły ciągu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="rozum-ciag", domain="rozumowanie", difficulty=2,
        title="Wykrycie reguły ciągu",
        prompt=(
            "Ciąg: 2, 6, 12, 20, 30, ?. Jaka jest następna liczba i na jakiej zasadzie?\n"
            "Format: `Następna: <liczba>` w pierwszej linii, uzasadnienie w drugiej."
        ),
        max_tokens=250,
        # prompt wymaga uzasadnienia w drugiej linii — gołe „42” nie jest odpowiedzią
        evaluator=number_is(42, min_uzasadnienie=4),
        expect="Następna: 42, bo każdy wyraz to n*(n+1): kolejne różnice rosną o dwa",
    )
]


def fill() -> None:
    register(_T)
