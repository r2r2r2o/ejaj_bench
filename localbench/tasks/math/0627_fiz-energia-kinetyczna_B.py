"""fiz-energia-kinetyczna — Fizyka: energia kinetyczna

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-energia-kinetyczna", domain="fizyka", difficulty=1, lang="pl", title="Fizyka: energia kinetyczna",
         prompt=("Ciało o masie 2 kg porusza się z prędkością 10 m/s. Ile wynosi energia kinetyczna? "
                 "Format: `Ek = <liczba> J`."),
         max_tokens=300,
         evaluator=has_num(100, 0.01, ["j", "dzul", "ek"]),
         expect="Ek = 100 J (½·2·10²).")
]


def fill() -> None:
    register(_T)
