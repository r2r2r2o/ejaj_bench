"""edge-monety — Zagadka: 12 monet z podwójną wagą

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="edge-monety", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Zagadka: 12 monet z podwójną wagą",
         prompt=("Masz 12 monet, jedna jest fałszywa (może być lżejsza ALBO cięższa). Ile ważeń na wadze "
                 "szalkowej wystarczy, by ją znaleźć i określić, czy jest lżejsza? Format: `Ważenia: <liczba>`."),
         max_tokens=400,
         evaluator=has_num(3, 1e-9, ["3", "ważen", "wazen"]),
         expect="3 ważenia (3³ = 27 > 24 możliwe przypadki: 12 monet × 2 kierunki).")
]


def fill() -> None:
    register(_T)
