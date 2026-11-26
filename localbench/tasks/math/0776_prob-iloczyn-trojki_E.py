"""prob-iloczyn-trojki — Prawdopodobieństwo: trzy niezależne zdarzenia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-iloczyn-trojki", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: trzy niezależne zdarzenia",
         prompt=("Trzy niezależne rzuty monetą. Ile wynosi prawdopodobieństwo trzech orłów pod rząd? "
                 "Format: `P = <ułamek>`."),
         max_tokens=250,
         evaluator=prob_set([0.125], ["1/8"]),
         expect="P = 1/8 (0,5³).")
]


def fill() -> None:
    register(_T)
