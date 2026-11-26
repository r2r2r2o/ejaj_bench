"""prob-karty-as — Prawdopodobieństwo: co najmniej jeden as

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-karty-as", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: co najmniej jeden as",
         prompt=("Losujesz 2 karty z talii 52 bez zwracania. Ile wynosi prawdopodobieństwo, że masz co "
                 "najmniej jednego asa? Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=prob_set([1 - 1128 / 1326], ["33/221"]),
         expect="P = 33/221 ≈ 0,1493 — liczone z dopełnienia: 1 − C(48,2)/C(52,2) = 1 − 1128/1326.")
]


def fill() -> None:
    register(_T)
