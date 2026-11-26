"""fiz-pulapka-jednostki — Edge case: jednostki (km/h → m/s)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-pulapka-jednostki", domain="fizyka", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: jednostki (km/h → m/s)",
         prompt=("Ciało ma prędkość 72 km/h. Podaj ją w m/s i wyjaśnij jedną linią, przez co się dzieli. "
                 "Format: `v = <liczba> m/s`."),
         max_tokens=350,
         evaluator=has_num(20, 0.01, ["m/s", "3.6", "3,6", "3600"]),
         expect="v = 20 m/s (dzielisz przez 3,6, bo 1 km/h = 1000/3600 m/s).")
]


def fill() -> None:
    register(_T)
