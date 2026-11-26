"""stat-odchylenie — Statystyka: odchylenie standardowe

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="stat-odchylenie", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: odchylenie standardowe",
         prompt=("Zbiór: 2, 4, 4, 4, 5, 5, 7, 9. Podaj odchylenie standardowe populacyjne (σ, nie z próby). "
                 "Format: `σ = <liczba>` z 2 miejscami."),
         max_tokens=500,
         evaluator=has_num(2.0, 0.01, ["σ", "sigma", "odchyl"]),
         expect="σ = 2 (średnia 5, suma kwadratów odchyleń 32, /8 = 4, √4 = 2).")
]


def fill() -> None:
    register(_T)
