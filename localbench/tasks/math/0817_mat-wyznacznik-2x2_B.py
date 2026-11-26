"""mat-wyznacznik-2x2 — Macierze: wyznacznik 2×2

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-wyznacznik-2x2", domain="macierze", difficulty=1, lang="pl",
         title="Macierze: wyznacznik 2×2",
         prompt="Podaj wyznacznik macierzy [[3, 8], [4, 6]]. Format: `det = <liczba>`.",
         max_tokens=250,
         evaluator=has_num(-14, 1e-9, ["det", "wyznacznik"]),
         expect="det = 3·6 − 8·4 = −14.")
]


def fill() -> None:
    register(_T)
