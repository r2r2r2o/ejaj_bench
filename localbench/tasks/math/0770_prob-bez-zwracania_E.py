"""prob-bez-zwracania — Prawdopodobieństwo: losowanie bez zwracania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-bez-zwracania", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: losowanie bez zwracania",
         prompt=("W koszu jest 5 kul czerwonych i 3 niebieskie. Losujesz 2 kule bez zwracania. Ile wynosi "
                 "prawdopodobieństwo, że obie są czerwone? Format: `P = <ułamek>`."),
         max_tokens=700,
         evaluator=prob_set([5 / 14], ["5/14"]),
         expect="P = 5/14 (5/8 · 4/7).")
]


def fill() -> None:
    register(_T)
