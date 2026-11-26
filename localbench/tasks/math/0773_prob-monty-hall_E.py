"""prob-monty-hall — Prawdopodobieństwo: paradoks Monty'ego Halla

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-monty-hall", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: paradoks Monty'ego Halla",
         prompt=("Monty Hall: wybierasz bramkę 1, prowadzący otwiera bramkę 3 z kozą. Jeśli zmienisz wybór, "
                 "jakie jest prawdopodobieństwo wygranej auta? Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=prob_set([2 / 3], ["2/3"]),
         expect="P = 2/3 — prowadzący nie otwiera bramki z autem, więc zmiana podwaja szansę.")
]


def fill() -> None:
    register(_T)
