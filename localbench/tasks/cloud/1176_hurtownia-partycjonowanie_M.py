"""hurtownia-partycjonowanie — Hurtownia: partycjonowanie tabeli faktów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="hurtownia-partycjonowanie", domain="hurtownia", difficulty=3, tags=STATIC,
             title="Hurtownia: partycjonowanie tabeli faktów",
             prompt=("Po co partycjonować dużą tabelę faktów i po jakiej kolumnie to robić? "
                     "Jakie są typowe pułapki?"),
             max_tokens=900,
             evaluator=must_have([["partycj"], ["dat", "dzien", "miesiac"],
                                  ["prune", "skanowan", "wycinan", "partition"]]),
             expect="Partycjonowanie po dacie (dzień/miesiąc) pozwala na partition pruning — "
                    "zapytania czytają tylko potrzebne partycje. Pułapki: zbyt drobne partycje "
                    "(overhead), partycjonowanie po kolumnie o wysokiej zmienności (np. ID) "
                    "i zapytania bez filtra po kolumnie partycjonowania.")
]


def fill() -> None:
    register(_T)
