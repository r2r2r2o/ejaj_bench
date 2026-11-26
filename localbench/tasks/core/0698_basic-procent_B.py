"""basic-procent — Matematyka: procent z liczby

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="basic-procent", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: procent z liczby",
         prompt="Ile to 15% z 200? Format: `Wynik: <liczba>`.",
         max_tokens=150, evaluator=has_num(30, 1e-9, ["wynik", "30"]), expect="Wynik: 30.")
]


def fill() -> None:
    register(_T)
