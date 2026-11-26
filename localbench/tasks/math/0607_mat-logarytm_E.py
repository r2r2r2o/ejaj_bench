"""mat-logarytm — Matematyka: logarytmy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-logarytm", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: logarytmy",
         prompt=("Oblicz: log2(32) + log10(0,001). Format: `Wynik: <liczba>`."),
         max_tokens=350,
         evaluator=has_num(2, 1e-9, ["wynik", "log", "2"]),
         expect="Wynik: 2 (5 + (−3)).")
]


def fill() -> None:
    register(_T)
