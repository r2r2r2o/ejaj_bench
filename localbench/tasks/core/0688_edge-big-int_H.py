"""edge-big-int — Edge case: silnia i duże liczby

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
import math

_T: list[Task] = [
    Task(key="edge-big-int", domain="kod", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: silnia i duże liczby",
         prompt=("Ile cyfr ma 1000! (silnia)? Odpowiedz liczbą (użyj `math.lgamma` albo `len(str(...))`). "
                 "Format: `Cyfr: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(2568, 1e-9, ["cyfr", "2568"]),
         expect="Cyfr: 2568.")
]


def fill() -> None:
    register(_T)
