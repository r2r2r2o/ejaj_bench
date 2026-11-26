"""fiz-energia-potencjalna — Fizyka: energia potencjalna

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-energia-potencjalna", domain="fizyka", difficulty=1, lang="pl", title="Fizyka: energia potencjalna",
         prompt=("Ciało 5 kg na wysokości 4 m (g = 10). Energia potencjalna? Format: `Ep = <liczba> J`."),
         max_tokens=450,
         evaluator=has_num(200, 0.01, ["j", "200"]),
         expect="Ep = 200 J (mgh).")
]


def fill() -> None:
    register(_T)
