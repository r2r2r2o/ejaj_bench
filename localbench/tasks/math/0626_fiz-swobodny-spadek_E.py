"""fiz-swobodny-spadek — Fizyka: swobodny spadek

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-swobodny-spadek", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: swobodny spadek",
         prompt=("Ciało spada swobodnie z 45 m (g = 10 m/s², pomijamy opór). Po jakim czasie uderzy w ziemię? "
                 "Format: `t = <liczba> s`."),
         max_tokens=300,
         evaluator=has_num(3, 0.01, ["s", "3", "sekund"]),
         expect="t = 3 s (h = ½gt² → 45 = 5t²).")
]


def fill() -> None:
    register(_T)
