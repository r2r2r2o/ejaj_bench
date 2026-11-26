"""fiz-droga-hamowania — Fizyka: droga hamowania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-droga-hamowania", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: droga hamowania",
         prompt=("Samochód jadący 20 m/s hamuje z przyspieszeniem −5 m/s². Jaką drogę przejedzie do zatrzymania? "
                 "Format: `Droga: <liczba> m`."),
         max_tokens=400,
         evaluator=has_num(40, 0.01, ["droga", "m", "40"]),
         expect="Droga: 40 m (s = v²/(2a) = 400/10).")
]


def fill() -> None:
    register(_T)
