"""mat-mnozenie — Macierze: mnożenie 2×2

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="mat-mnozenie", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: mnożenie 2×2",
         prompt=("Pomnóż macierze A = [[1, 2], [3, 4]] i B = [[5, 6], [7, 8]] (A·B). "
                 "Format: `A·B = [[a, b], [c, d]]`."),
         max_tokens=350,
         evaluator=seq([[19, 22], [43, 50]]),
         expect="A·B = [[19, 22], [43, 50]].")
]


def fill() -> None:
    register(_T)
