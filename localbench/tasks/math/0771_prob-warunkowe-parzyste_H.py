"""prob-warunkowe-parzyste — Pułapka: prawdopodobieństwo warunkowe

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-warunkowe-parzyste", domain="prawdopodobienstwo", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: prawdopodobieństwo warunkowe",
         prompt=("Rzucamy dwiema kostkami. Wiesz, że suma oczek jest PARZYSTA. Ile wynosi prawdopodobieństwo, "
                 "że suma wynosi 8? Format: `P = <ułamek>`."),
         max_tokens=500,
         evaluator=prob_set([5 / 18], ["5/18"]),
         expect="P = 5/18, a nie 5/36: przy parzystej sumie mamy 18 par, z czego 5 daje 8.")
]


def fill() -> None:
    register(_T)
