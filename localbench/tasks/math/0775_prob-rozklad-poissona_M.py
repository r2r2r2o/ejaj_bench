"""prob-rozklad-poissona — Prawdopodobieństwo: rozkład Poissona

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="prob-rozklad-poissona", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: rozkład Poissona",
         prompt=("Liczba zgłoszeń na minutę ma rozkład Poissona z λ = 3. Ile wynosi P(X = 2)? Podaj z "
                 "dokładnością do 3 miejsc (e ≈ 2,71828). Format: `P = <liczba>`."),
         max_tokens=350,
         evaluator=has_num(0.224, 0.002, ["poisson", "e-3", "e^-3", "e⁻³", "λ", "lambda"]),
         expect="P = e⁻³·3²/2 ≈ 0,224.")
]


def fill() -> None:
    register(_T)
