"""basic-ulamek — Matematyka: ułamek

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-ulamek", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: ułamek",
         prompt="Ile to 3/4 + 1/8? Podaj ułamek nieskracalny. Format: `Wynik: <ułamek>`.",
         max_tokens=150, evaluator=kw([("7/8", ["7/8", "0.875", "0,875"])]), expect="Wynik: 7/8.")
]


def fill() -> None:
    register(_T)
