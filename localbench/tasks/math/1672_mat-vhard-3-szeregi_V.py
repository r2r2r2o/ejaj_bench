"""mat-vhard-3-szeregi — Matematyka: suma szeregu geometrycznego

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-vhard-3-szeregi", domain="matematyka", difficulty=4,
             title="Matematyka: suma szeregu geometrycznego",
             prompt=("Oblicz sumę nieskończonego szeregu: 3/4 + 3/16 + 3/64 + 3/256 + ... Podaj "
                     "wynik jako ułamek dziesiętny."),
             max_tokens=450,
             evaluator=number_is(1.0, tol=0.001),
             expect="1. Szereg geometryczny o a = 3/4 i q = 1/4, suma = a/(1−q) = (3/4)/(3/4) = 1. "
                    "Uwaga: żaden wyraz ani iloraz nie jest równy wynikowi — nie da się go odczytać "
                    "z treści. Częsty błąd: „prawie 1, ale nie 1” albo 0,999.",
             solution="Szereg geometryczny: a = 3/4, q = 1/4, więc S = a/(1−q) = (3/4)/(3/4) = 1. "
                      "Suma jest dokładnie 1, choć żaden wyraz szeregu nie jest równy 1.")
]


def fill() -> None:
    register(_T)
