"""vec-kat-miedzy — Wektory: kąt między wektorami

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="vec-kat-miedzy", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: kąt między wektorami",
         prompt=("Jaki kąt tworzą wektory a = [1, 0, 0] i b = [1, 1, 0]? Podaj w stopniach. "
                 "Format: `Kąt: <liczba>°`."),
         max_tokens=400,
         evaluator=has_num(45, 1e-6, ["kąt", "kat", "45"]),
         expect="Kąt: 45° (cos = 1/√2).")
]


def fill() -> None:
    register(_T)
