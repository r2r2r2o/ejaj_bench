"""prob-urny-bayes — Prawdopodobieństwo: urny i prawdopodobieństwo odwrotne

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-urny-bayes", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: urny i prawdopodobieństwo odwrotne",
         prompt=("Dwie urny: A (2 czerwone, 3 białe), B (4 czerwone, 1 biała). Losujesz urnę z p = 1/2, "
                 "potem jedną kulę — wypadła czerwona. Jakie jest prawdopodobieństwo, że losowałeś z urny A? "
                 "Format: `P(A|czerwona) = <liczba>`."),
         max_tokens=900,
         evaluator=prob_set([1 / 3], ["1/3"]),
         expect="P = 1/3 (P(A∩R)=0,5·0,4=0,2; P(B∩R)=0,5·0,8=0,4; 0,2/0,6).")
]


def fill() -> None:
    register(_T)
