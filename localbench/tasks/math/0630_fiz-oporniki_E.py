"""fiz-oporniki — Fizyka: łączenie oporników

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-oporniki", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: łączenie oporników",
         prompt=("Dwa oporniki 6 Ω i 3 Ω połączone równolegle. Jaka jest oporność zastępcza? "
                 "Format: `R = <liczba> Ω`."),
         max_tokens=300,
         evaluator=has_num(2, 0.01, ["ω", "om", "r"]),
         expect="R = 2 Ω (1/R = 1/6 + 1/3).")
]


def fill() -> None:
    register(_T)
