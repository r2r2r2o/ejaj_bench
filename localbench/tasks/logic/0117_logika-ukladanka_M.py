"""logika-ukladanka — Zagadka z przypisaniem

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="logika-ukladanka", domain="logika", difficulty=3,
        title="Zagadka z przypisaniem",
        prompt=(
            "Trzy osoby (Ania, Bartek, Celina) mieszkają w trzech miastach: Warszawa, Kraków, Gdańsk — każda w innym.\n"
            "Ania nie mieszka w Warszawie. Bartek mieszka w Gdańsku. Gdzie mieszka Celina?\n"
            "Format: `Celina: <miasto>`."
        ),
        max_tokens=300,
        evaluator=matches(r"celina:\s*warszaw"),
        expect="Celina: Warszawa",
    )
]


def fill() -> None:
    register(_T)
