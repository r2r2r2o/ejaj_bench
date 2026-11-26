"""mat-pulapka-srednia-szybkosci — Edge case: średnia prędkość

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-pulapka-srednia-szybkosci", domain="matematyka", difficulty=4, lang="pl", tags=["edge"],
         title="Edge case: średnia prędkość",
         prompt=("Samochód przejechał 60 km z prędkością 60 km/h i wrócił z prędkością 30 km/h. "
                 "Jaka była średnia prędkość całej podróży? Format: `Średnia: <liczba> km/h`."),
         max_tokens=400,
         evaluator=has_num(40, 0.01, ["średnia", "srednia", "harmoniczn", "40"]),
         expect="Średnia: 40 km/h — to średnia harmoniczna (120 km / 3 h), nie arytmetyczna 45.")
]


def fill() -> None:
    register(_T)
