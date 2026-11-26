"""mat-rownanie-liniowe — Matematyka: równanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-rownanie-liniowe", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: równanie",
         prompt=("Rozwiąż: 3(x − 2) = 2(x + 5) − 1. Podaj x. Format: `x = <liczba>`."),
         max_tokens=250,
         evaluator=has_num(15, 1e-9, ["x", "15"]),
         expect="x = 15 (3x − 6 = 2x + 9 → x = 15).")
]


def fill() -> None:
    register(_T)
