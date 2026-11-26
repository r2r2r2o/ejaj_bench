"""u-top-det-macierz — Macierze: wyznacznik i odwrotność 3×3

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="u-top-det-macierz", domain="macierze", difficulty=5,
             title="Macierze: wyznacznik i odwrotność 3×3",
             prompt=(
                 "Dana jest macierz A = [[2, 1, 1], [1, 3, 2], [1, 0, 0]]. "
                 "Podaj jej wyznacznik ORAZ pierwszy wiersz macierzy odwrotnej A⁻¹, "
                 "w formacie:\n`det: <liczba>`\n`wiersz1: <a> <b> <c>`"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["det: -1"],
                 ["wiersz1: 0 0 1"],
             ]),
             expect="det = −1; pierwszy wiersz A⁻¹ = [0, 0, 1]. Sprawdzenie: A⁻¹ = "
                    "[[0,0,1],[-2,1,3],[3,-1,-5]]. Iloczyn A·A⁻¹ = I.",
             solution="det: -1\nwiersz1: 0 0 1")
]


def fill() -> None:
    register(_T)
