"""basic-srednia — Matematyka: średnia

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="basic-srednia", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: średnia",
         prompt="Średnia z liczb 2, 4, 6, 8. Format: `Średnia: <liczba>`.",
         max_tokens=150, evaluator=has_num(5, 1e-9, ["średnia", "srednia", "5"]), expect="Średnia: 5.")
]


def fill() -> None:
    register(_T)
