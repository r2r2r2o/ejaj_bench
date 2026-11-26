"""mat-transpozycja — Macierze: transpozycja

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="mat-transpozycja", domain="macierze", difficulty=1, lang="pl",
         title="Macierze: transpozycja",
         prompt="Podaj transpozycję macierzy [[1, 2, 3], [4, 5, 6]]. Format: `Aᵀ = [[..],[..],[..]]`.",
         max_tokens=300,
         evaluator=seq([[1, 4], [2, 5], [3, 6]]),
         expect="Aᵀ = [[1, 4], [2, 5], [3, 6]] (wiersze stają się kolumnami).")
]


def fill() -> None:
    register(_T)
