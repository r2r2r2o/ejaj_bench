"""pl-idiom — Znaczenie powiedzenia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-idiom", domain="polski", difficulty=2,
        title="Znaczenie powiedzenia",
        prompt=("Wyjaśnij jednym zdaniem, co znaczy powiedzenie „rzucać grochem o ścianę”."),
        max_tokens=200,
        evaluator=any_group([["bezskuteczni", "na próżno", "bez efektu", "daremnie", "nie przynosi", "bez rezultatu", "marnować"]]),
        expect="mówić/działać bezskutecznie",
    )
]


def fill() -> None:
    register(_T)
