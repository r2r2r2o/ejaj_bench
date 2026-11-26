"""prob-rozkład-dwumianowy — Prawdopodobieństwo: rozkład dwumianowy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-rozkład-dwumianowy", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: rozkład dwumianowy",
         prompt=("Rzucasz monetą 5 razy. Ile wynosi prawdopodobieństwo dokładnie 2 orłów? "
                 "Format: `P = <liczba>`."),
         max_tokens=400,
         evaluator=prob_set([10 / 32], ["10/32", "5/16"]),
         expect="P = 10/32 = 5/16 = 0,3125 — rozkład dwumianowy: C(5,2)/2⁵.")
]


def fill() -> None:
    register(_T)
