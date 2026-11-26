"""ds-bst-przejscie — Struktury: BST — przejście pre-order

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.shard06_numeric import sequence

_T: list[Task] = [
    Task(key="ds-bst-przejscie", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: BST — przejście pre-order",
         prompt=("Budujesz BST wstawiając kolejno 50, 30, 70, 20, 40, 60, 80. Podaj przejście PRE-ORDER. "
                 "Format: `Pre-order: a, b, c, ...`."),
         max_tokens=300,
         evaluator=sequence("bst"),
         expect="Pre-order: 50, 30, 20, 40, 70, 60, 80 (korzeń, lewe poddrzewo, prawe).")
]


def fill() -> None:
    register(_T)
