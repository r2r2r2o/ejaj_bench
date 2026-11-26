"""prob-kostka-suma — Prawdopodobieństwo: suma > 9 dwiema kostkami

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import frac_or_dec

_T: list[Task] = [
    Task(key="prob-kostka-suma", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: suma > 9 dwiema kostkami",
         prompt=("Rzucamy dwiema kostkami. Jakie jest prawdopodobienstwo sumy większej od 9? Podaj ułamek. "
                 "Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=frac_or_dec([1 / 6], ["1/6", "6/36"], tol=0.01),
         expect="P = 6/36 = 1/6 (sumy 10, 11, 12: 3+2+1 = 6 przypadków).")
]


def fill() -> None:
    register(_T)
