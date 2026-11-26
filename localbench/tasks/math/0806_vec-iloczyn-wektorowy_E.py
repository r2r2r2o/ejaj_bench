"""vec-iloczyn-wektorowy — Wektory: iloczyn wektorowy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="vec-iloczyn-wektorowy", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: iloczyn wektorowy",
         prompt="Oblicz a × b dla a = [1, 2, 3] i b = [4, 5, 6]. Format: `a × b = [x, y, z]`.",
         max_tokens=300,
         evaluator=seq([[-3, 6, -3]]),
         expect="a × b = [−3, 6, −3].")
]


def fill() -> None:
    register(_T)
