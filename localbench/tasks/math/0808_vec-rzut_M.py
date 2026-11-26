"""vec-rzut — Wektory: rzut prostopadły

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="vec-rzut", domain="wektory", difficulty=3, lang="pl",
         title="Wektory: rzut prostopadły",
         prompt=("Oblicz rzut wektora b = [3, 1, 1] na kierunek a = [1, 2, 2]. "
                 "Format: `proj_a(b) = [x, y, z]`."),
         max_tokens=500,
         evaluator=seq([[7 / 9, 14 / 9, 14 / 9]], tol=2e-3),
         expect="proj = (7/9)·[1,2,2] = [0,7778, 1,5556, 1,5556].")
]


def fill() -> None:
    register(_T)
