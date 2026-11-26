"""basic-sortowanie — Logika: uporządkuj liczby

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-sortowanie", domain="logika", difficulty=1, lang="pl", title="Logika: uporządkuj liczby",
         prompt="Uporządkuj rosnąco: 9, 2, 14, 7, 3. Format: `Kolejność: A, B, C, D, E`.",
         max_tokens=150, evaluator=kw([("2", ["2, 3", "2,3", "2 3"]), ("14", ["14"])]),
         expect="Kolejność: 2, 3, 7, 9, 14.")
]


def fill() -> None:
    register(_T)
