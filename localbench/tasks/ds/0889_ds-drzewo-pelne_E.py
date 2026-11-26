"""ds-drzewo-pelne — Struktury: pełne drzewo binarne

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="ds-drzewo-pelne", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: pełne drzewo binarne",
         prompt=("Ile węzłów ma drzewo binarne o czterech poziomach, w którym wszystkie poziomy są całkowicie wypełnione (korzeń na poziomie 1)? "
                 "Format: `Węzły: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(15, 1e-9, ["węzł", "wezl", "poziom"]),
         expect="Węzły: 15 = 2⁴ − 1.")
]


def fill() -> None:
    register(_T)
