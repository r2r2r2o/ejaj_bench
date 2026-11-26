"""prob-sum-2-kostki — Prawdopodobieństwo: suma dwóch kostek

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set
from localbench.tasks._internal.probability_notation import accept_latex_fraction

_T: list[Task] = [
    Task(key="prob-sum-2-kostki", domain="prawdopodobienstwo", difficulty=1, lang="pl",
         title="Prawdopodobieństwo: suma dwóch kostek",
         prompt=("Rzucamy dwiema kostkami. Ile wynosi prawdopodobieństwo, że suma oczek wyniesie 8? "
                 "Format: `P = <liczba>` (ułamek lub liczba)."),
         max_tokens=350,
         evaluator=accept_latex_fraction(prob_set([5 / 36], ["5/36"])),
         expect="P = 5/36 ≈ 0,1389 — sprzyjające pary: (2,6), (3,5), (4,4), (5,3), (6,2).")
]


def fill() -> None:
    register(_T)
