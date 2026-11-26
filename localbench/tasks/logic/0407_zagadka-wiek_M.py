"""zagadka-wiek — Zagadka: wiek córek

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="zagadka-wiek", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: wiek córek",
        prompt=(
            "Ojciec ma 40 lat, syn 10. Za ile lat ojciec będzie dokładnie dwa razy starszy od syna? "
            "Format: `Za: <liczba> lat`."
        ),
        max_tokens=300,
        evaluator=number_is(20),
        expect="20 lat (60 i 30)",
    )
]


def fill() -> None:
    register(_T)
