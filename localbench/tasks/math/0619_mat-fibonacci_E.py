"""mat-fibonacci — Matematyka: Fibonacci

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-fibonacci", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: Fibonacci",
         prompt=("Ile wynosi 20. wyraz ciągu Fibonacciego, jeśli F(1) = 1, F(2) = 1? "
                 "Format: `F(20) = <liczba>`."),
         max_tokens=350,
         evaluator=has_num(6765, 1e-9, ["6765", "f(20)"], require_leading=False),
         expect="F(20) = 6765.")
]


def fill() -> None:
    register(_T)
