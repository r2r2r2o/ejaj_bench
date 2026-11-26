"""pl-antonimy — Antonimy

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-antonimy", domain="polski", difficulty=1,
        title="Antonimy",
        prompt=(
            "Podaj antonimy słów: gorący, ciężki, wcześnie, otwierać.\n"
            "Format: cztery pary `słowo - antonim`, każda w nowej linii."
        ),
        max_tokens=200,
        evaluator=any_group([["zimny", "chłodny"], ["lekki"], ["późno", "pozno"], ["zamykać", "zamykac"]]),
        expect="zimny / lekki / późno / zamykać",
    )
]


def fill() -> None:
    register(_T)
