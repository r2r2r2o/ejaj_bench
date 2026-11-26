"""ds-hash-probing — Struktury: tablica mieszająca i liniowe próbkowanie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="ds-hash-probing", domain="struktury_danych", difficulty=3, lang="pl",
         title="Struktury: tablica mieszająca i liniowe próbkowanie",
         prompt=("Tablica rozmiaru 7, h(k) = k mod 7, kolizje przez liniowe próbkowanie. Wstawiasz kolejno "
                 "7, 14, 21. Ile ŁĄCZNIE prób (sondowań) wykonają te trzy wstawienia? "
                 "Format: `Próby: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(6, 1e-9, ["prób", "prob", "sondow", "liniow"]),
         expect="Próby: 6 — 7→indeks 0 (1 próba), 14→0 zajęty, 1 (2), 21→0,1 zajęte, 2 (3).")
]


def fill() -> None:
    register(_T)
