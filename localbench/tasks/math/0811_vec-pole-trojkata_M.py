"""vec-pole-trojkata — Wektory: pole trójkąta z wektorów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="vec-pole-trojkata", domain="wektory", difficulty=3, lang="pl",
         title="Wektory: pole trójkąta z wektorów",
         prompt=("Pole trójkąta o wierzchołkach A = (0,0,0), B = (4,1,0), C = (2,3,0) to połowa długości "
                 "iloczynu wektorowego AB × AC. Podaj pole. Format: `Pole: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(5, 1e-6, ["pole", "trójkąt", "trojkat"]),
         expect="Pole: 5 (|AB × AC| = |[0, 0, 10]| = 10; 10/2).")
]


def fill() -> None:
    register(_T)
