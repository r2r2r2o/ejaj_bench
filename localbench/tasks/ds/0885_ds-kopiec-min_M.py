"""ds-kopiec-min — Struktury: kopiec binarny (tablica)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.shard06_numeric import sequence

_T: list[Task] = [
    Task(key="ds-kopiec-min", domain="struktury_danych", difficulty=3, lang="pl",
         title="Struktury: kopiec binarny (tablica)",
         prompt=("Do pustego kopca minimum wstawiasz kolejno 5, 3, 8, 1. Podaj reprezentację tablicową "
                 "kopca po wszystkich wstawieniach. Format: `Kopiec: [a, b, c, d]`."),
         max_tokens=400,
         evaluator=sequence("heap"),
         expect="Kopiec: [1, 3, 8, 5] — przy naprawie przez podnoszenie (bubble-up).")
]


def fill() -> None:
    register(_T)
