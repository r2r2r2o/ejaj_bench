"""mat-prawd-karty — Matematyka: prawdopodobieństwo z kart

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import frac_or_dec

_T: list[Task] = [
    Task(key="mat-prawd-karty", domain="matematyka", difficulty=3, lang="pl", title="Matematyka: prawdopodobieństwo z kart",
         prompt=("Z talii 52 kart losujemy jedną. Jakie jest prawdopodobienstwo, że będzie to kier lub figura? "
                 "Podaj ułamek. Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=frac_or_dec([22 / 52, 11 / 26], ["22/52", "11/26"], tol=0.01),
         expect="P = 22/52 = 11/26 (13 kierów + 12 figur − 3 figury w kierach).")
]


def fill() -> None:
    register(_T)
