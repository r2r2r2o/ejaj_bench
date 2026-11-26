"""mat-macierz-odwrotna — Macierze: macierz odwrotna 2×2

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="mat-macierz-odwrotna", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: macierz odwrotna 2×2",
         prompt=("Oblicz macierz odwrotną do [[4, 7], [2, 6]]. Format: `A⁻¹ = [[a, b], [c, d]]`."),
         max_tokens=500,
         evaluator=seq([[0.6, -0.7], [-0.2, 0.4]], tol=2e-3),
         expect="A⁻¹ = [[0,6, −0,7], [−0,2, 0,4]] — to 1/10 · [[6, −7], [−2, 4]].")
]


def fill() -> None:
    register(_T)
