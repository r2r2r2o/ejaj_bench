"""prob-przynajmniej-jedna-szostka — Prawdopodobieństwo: co najmniej jedna szóstka

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-przynajmniej-jedna-szostka", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: co najmniej jedna szóstka",
         prompt=("Rzucasz kostką 3 razy. Ile wynosi prawdopodobieństwo, że co najmniej raz wypadnie 6? "
                 "Format: `P = <ułamek>`."),
         max_tokens=700,
         evaluator=prob_set([91 / 216], ["91/216"]),
         expect="P = 91/216 ≈ 0,4213 — z dopełnienia: 1 − (5/6)³.")
]


def fill() -> None:
    register(_T)
