"""prob-drzewo — Prawdopodobieństwo: drzewo decyzyjne

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import frac_or_dec

_T: list[Task] = [
    Task(key="prob-drzewo", domain="prawdopodobienstwo", difficulty=3, lang="pl", title="Prawdopodobieństwo: drzewo decyzyjne",
         prompt=("Trzy urny: pierwsza ma 2 białe i 1 czarną, druga 1 białą i 2 czarne, trzecia 3 białe. "
                 "Losujemy urnę (prawdopodobieństwa równe), potem kulę. Jakie jest prawdopodobienstwo białej? "
                 "Format: `P(biała) = <ułamek>`."),
         max_tokens=1000,
         evaluator=frac_or_dec([0.6667], ["2/3", "4/6", "6/9"], tol=0.02),
         expect="P(biała) = (1/3)(2/3) + (1/3)(1/3) + (1/3)(1) = 2/9 + 1/9 + 3/9 = 6/9 = 2/3.")
]


def fill() -> None:
    register(_T)
