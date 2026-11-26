"""mat-mnozenie-2x3 — Macierze: wymiary 2×3 · 3×2

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="mat-mnozenie-2x3", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: wymiary 2×3 · 3×2",
         prompt=("Pomnóż A = [[1, 2, 3], [4, 5, 6]] przez B = [[7, 8], [9, 10], [11, 12]]. "
                 "Format: `A·B = [[x, y], [z, w]]`."),
         max_tokens=550,
         evaluator=seq([[58, 64], [139, 154]]),
         expect="A·B = [[58, 64], [139, 154]].")
]


def fill() -> None:
    register(_T)
