"""alg-schody-kroki — Algorytmy: dynamiczne programowanie (schody)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="alg-schody-kroki", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: dynamiczne programowanie (schody)",
         prompt=("Ile jest sposobów wejścia po 10 schodkach, jeśli można wchodzić po 1 lub 2 stopnie? "
                 "Format: `Sposoby: <liczba>`."),
         max_tokens=400,
         evaluator=has_num(89, 1e-9, ["sposob", "fibonacc"]),
         expect="Sposoby: 89 (ciąg Fibonacciego: f(10) = 89 dla f(1)=1, f(2)=2).")
]


def fill() -> None:
    register(_T)
