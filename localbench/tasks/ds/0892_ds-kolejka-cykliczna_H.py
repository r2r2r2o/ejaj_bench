"""ds-kolejka-cykliczna — Pułapka: kolejka cykliczna

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="ds-kolejka-cykliczna", domain="struktury_danych", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: kolejka cykliczna",
         prompt=("Kolejka cykliczna w tablicy rozmiaru 5 ma head = 4 i tail = 1 (indeksy, bez licznika). "
                 "head wskazuje następny element do odczytu, tail następne wolne miejsce do zapisu. "
                 "Ile elementów zawiera, jeśli używamy jednego wolnego slotu? Format: `Elementów: <liczba>`."),
         max_tokens=350,
         evaluator=has_num(2, 1e-9, ["element", "slotu", "rozmiar"]),
         expect="Elementów: 2 — (1 − 4) mod 5 = 2.")
]


def fill() -> None:
    register(_T)
