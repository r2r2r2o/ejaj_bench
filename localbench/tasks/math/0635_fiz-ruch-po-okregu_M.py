"""fiz-ruch-po-okregu — Fizyka: przyspieszenie dośrodkowe

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-ruch-po-okregu", domain="fizyka", difficulty=3, lang="pl", title="Fizyka: przyspieszenie dośrodkowe",
         prompt=("Ciało porusza się po okręgu o promieniu 2 m z prędkością 6 m/s. Ile wynosi przyspieszenie "
                 "dośrodkowe? Format: `a = <liczba> m/s²`."),
         max_tokens=300,
         evaluator=has_num(18, 0.01, ["m/s", "18", "dośrodk", "dosrodk"]),
         expect="a = 18 m/s² (v²/r = 36/2).")
]


def fill() -> None:
    register(_T)
