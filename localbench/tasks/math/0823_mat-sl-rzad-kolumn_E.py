"""mat-sl-rzad-kolumn — Macierze: ślad macierzy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-sl-rzad-kolumn", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: ślad macierzy",
         prompt="Podaj ślad (trace) macierzy [[1, 2], [3, 4]]. Format: `trace = <liczba>`.",
         max_tokens=250,
         evaluator=has_num(5, 1e-9, ["trace", "ślad", "slad"]),
         expect="trace = 1 + 4 = 5.")
]


def fill() -> None:
    register(_T)
