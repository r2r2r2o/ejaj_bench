"""mat-suma-gaussa — Matematyka: suma 1..100

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-suma-gaussa", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: suma 1..100",
         prompt=("Ile wynosi suma liczb od 1 do 100 włącznie? Format: `Suma: <liczba>`."),
         max_tokens=200,
         evaluator=has_num(5050, 1e-6, ["suma", "gauss", "100"]),
         expect="Suma: 5050 (100·101/2).")
]


def fill() -> None:
    register(_T)
