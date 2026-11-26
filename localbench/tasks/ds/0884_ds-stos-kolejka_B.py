"""ds-stos-kolejka — Struktury: stos vs kolejka (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="ds-stos-kolejka", domain="struktury_danych", difficulty=1, lang="pl",
         title="Struktury: stos vs kolejka (banalne)",
         prompt=("Czym różni się stos od kolejki? Podaj zasadę (LIFO/FIFO) i po jednym przykładzie "
                 "zastosowania dla każdej struktury."),
         max_tokens=650,
         evaluator=kw([("stos LIFO", ["lifo", "last in", "ostatni na wejściu", "ostatni na wejsciu",
                                      "ostatni wchodzi"]),
                       ("kolejka FIFO", ["fifo", "first in", "pierwszy na wejściu", "pierwszy wchodzi"]),
                       ("przykłady", ["undo", "cofnij", "historia", "nawias", "rekurencj", "call stack",
                                      "drukark", "kolejk", "bufor", "bfs", "wszerz", "dfs"])]),
         expect="Stos jest LIFO (np. undo / rekurencja), kolejka FIFO (np. bufor wydruku / BFS).")
]


def fill() -> None:
    register(_T)
