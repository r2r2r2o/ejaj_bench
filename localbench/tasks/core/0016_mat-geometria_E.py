"""mat-geometria — Geometria: pole i obwód

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="mat-geometria", domain="matematyka", difficulty=2,
        title="Geometria: pole i obwód",
        prompt=(
            "Prostokąt ma przekątną 13 cm i jeden bok 5 cm. Podaj pole i obwód.\n"
            "Format: `Pole=<liczba> cm2, Obwód=<liczba> cm`."
        ),
        max_tokens=500,
        evaluator=any_group([["pole=60"], ["obwod=34", "obwód=34"]]),
        expect="Pole=60 cm2, Obwód=34 cm.",
    )
]


def fill() -> None:
    register(_T)
