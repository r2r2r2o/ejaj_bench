"""alg-lis-dlugosc — Algorytmy: najdłuższy rosnący podciąg

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="alg-lis-dlugosc", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: najdłuższy rosnący podciąg",
         prompt=("Dla ciągu [10, 9, 2, 5, 3, 7, 101, 18] podaj długość najdłuższego ściśle rosnącego "
                 "podciągu. Format: `Długość: <liczba>`."),
         max_tokens=300,
         evaluator=has_num(4, 1e-9, ["długoś", "dlugos", "podciąg", "podciag"]),
         expect="Długość: 4 — np. 2, 3, 7, 101 (lub 2, 3, 7, 18).")
]


def fill() -> None:
    register(_T)
