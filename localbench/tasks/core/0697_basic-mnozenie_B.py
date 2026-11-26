"""basic-mnozenie — Matematyka: mnożenie

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="basic-mnozenie", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: mnożenie",
         prompt="Ile to 12 × 12? Format: `Wynik: <liczba>`.",
         max_tokens=150, evaluator=has_num(144, 1e-9, ["wynik", "144"]), expect="Wynik: 144.")
]


def fill() -> None:
    register(_T)
