"""mat-ciag-aritmetyczny — Matematyka: ciąg arytmetyczny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-ciag-aritmetyczny", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: ciąg arytmetyczny",
         prompt=("W ciągu arytmetycznym a1 = 3, a10 = 39. Ile wynosi a5? Format: `a5: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(19, 1e-6, ["a5", "arytm"]),
         expect="a5: 19 (r = 4, a5 = 3 + 4·4 = 19).")
]


def fill() -> None:
    register(_T)
