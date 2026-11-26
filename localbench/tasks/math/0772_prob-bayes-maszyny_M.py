"""prob-bayes-maszyny — Prawdopodobieństwo: Bayes w produkcji

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-bayes-maszyny", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: Bayes w produkcji",
         prompt=("Maszyna A robi 60% części z 1% braków, maszyna B 40% z 5% braków. Wybrana część jest wadliwa. "
                 "Jakie jest prawdopodobieństwo, że pochodzi z maszyny B? Format: `P(B|wadliwa) = <liczba>`."),
         max_tokens=550,
         # F0426: 0,006 + 0,02 = 0,026 (nie 0,032); 0,02/0,026 = 10/13.
         evaluator=prob_set([10 / 13], ["10/13"]),
         expect="P = 10/13 ≈ 0,7692 (0,4·0,05 / (0,6·0,01 + 0,4·0,05) = 0,02/0,026).")
]


def fill() -> None:
    register(_T)
