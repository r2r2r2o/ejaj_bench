"""mat-wyznacznik-3x3 — Macierze: wyznacznik 3×3

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-wyznacznik-3x3", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: wyznacznik 3×3",
         prompt="Oblicz wyznacznik macierzy [[1, 2, 3], [4, 5, 6], [7, 8, 10]]. Format: `det = <liczba>`.",
         max_tokens=500,
         evaluator=has_num(-3, 1e-9, ["det", "wyznacznik"]),
         expect="det = −3. Rozwinięcie Laplace'a: 1·(50−48) − 2·(40−42) + 3·(32−35) = 2 + 4 − 9.")
]


def fill() -> None:
    register(_T)
