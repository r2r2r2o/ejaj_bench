"""basic-stolica-francji — Wiedza: stolica Francji

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-stolica-francji", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: stolica Francji",
         prompt="Podaj stolicę Francji. Format: `Stolica: <nazwa>`.",
         max_tokens=150, evaluator=kw([("Paryż", ["paryż", "paryz", "paris"])]),
         expect="Stolica: Paryż.")
]


def fill() -> None:
    register(_T)
