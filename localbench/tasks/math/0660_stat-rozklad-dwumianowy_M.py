"""stat-rozklad-dwumianowy — Prawdopodobieństwo: rozkład dwumianowy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import frac_or_dec
from localbench.tasks._internal.probability_notation import accept_latex_fraction

_T: list[Task] = [
    Task(key="stat-rozklad-dwumianowy", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: rozkład dwumianowy",
         prompt=("Rzucamy 4 razy monetą. Jakie jest prawdopodobienstwo dokładnie 3 orłów? Podaj ułamek. "
                 "Format: `P = <ułamek>`."),
         max_tokens=300,
         evaluator=accept_latex_fraction(frac_or_dec([0.25], ["1/4", "4/16"], tol=0.01)),
         expect="P = 4/16 = 1/4 (C(4,3)/2⁴).")
]


def fill() -> None:
    register(_T)
