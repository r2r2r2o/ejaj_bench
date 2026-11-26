"""basic-dodawanie — Matematyka: dodawanie

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="basic-dodawanie", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: dodawanie",
         prompt="Ile to 17 + 26? Format: `Wynik: <liczba>`.",
         max_tokens=150, evaluator=has_num(43, 1e-9, ["wynik", "43"]), expect="Wynik: 43.")
]


def fill() -> None:
    register(_T)
