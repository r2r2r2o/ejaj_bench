"""fiz-pulapka-srednia-predkosc — Edge case: prędkość średnia a średnia prędkości

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-pulapka-srednia-predkosc", domain="fizyka", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: prędkość średnia a średnia prędkości",
         prompt=("Rowerzysta jedzie 30 km z 15 km/h i 30 km z 30 km/h. Podaj prędkość średnią (nie średnią "
                 "prędkości). Format: `v_śr = <liczba> km/h`."),
         max_tokens=400,
         evaluator=has_num(20, 0.01, ["km/h", "20", "harmoniczn"]),
         expect="v_śr = 20 km/h (60 km / 3 h).")
]


def fill() -> None:
    register(_T)
