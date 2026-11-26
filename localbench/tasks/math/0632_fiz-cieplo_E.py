"""fiz-cieplo — Fizyka: ciepło właściwe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-cieplo", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: ciepło właściwe",
         prompt=("Ile energii trzeba, by ogrzać 2 kg wody o 30 K? Ciepło właściwe wody 4200 J/(kg·K). "
                 "Podaj w kJ. Format: `Q = <liczba> kJ`."),
         max_tokens=700,
         evaluator=has_num(252, 0.5, ["kj", "252", "q"]),
         expect="Q = 252 kJ (2·4200·30 = 252 000 J).")
]


def fill() -> None:
    register(_T)
