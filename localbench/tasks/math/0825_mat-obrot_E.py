"""mat-obrot — Macierze: macierz obrotu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="mat-obrot", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: macierz obrotu",
         prompt=("Zastosuj macierz obrotu o 90° (przeciwnie do ruchu wskazówek zegara): [[0, −1], [1, 0]] "
                 "do wektora [1, 0]. Format: `Wynik: [x, y]`."),
         max_tokens=300,
         evaluator=seq([[0, 1]]),
         expect="Wynik: [0, 1] — wektor (1,0) obraca się w (0,1).")
]


def fill() -> None:
    register(_T)
