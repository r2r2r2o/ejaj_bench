"""alg-levenshtein — Algorytmy: odległość edycyjna

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="alg-levenshtein", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: odległość edycyjna",
         prompt=("Jaka jest odległość Levenshteina między `kitten` i `sitting` (wstawienie/usunięcie/zamiana "
                 "znaku = 1)? Format: `Odległość: <liczba>`."),
         max_tokens=300,
         evaluator=has_num(3, 1e-9, ["odległoś", "odleglos", "edycyjn"]),
         expect="Odległość: 3 (k→s, e→i, +g).")
]


def fill() -> None:
    register(_T)
