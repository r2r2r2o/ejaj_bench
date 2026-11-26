"""mat-rzad — Macierze: rząd macierzy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-rzad", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: rząd macierzy",
         prompt=("Podaj rząd macierzy [[1, 2, 3], [2, 4, 6], [1, 1, 1]]. Format: `rząd = <liczba>`."),
         max_tokens=300,
         evaluator=has_num(2, 1e-9, ["rząd", "rzad", "rank"]),
         expect="rząd = 2 (drugi wiersz jest 2× pierwszy; pierwszy i trzeci są niezależne).")
]


def fill() -> None:
    register(_T)
