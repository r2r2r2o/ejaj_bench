"""mat-pulapka-procent-procent — Edge case: podwyżka i obniżka

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-pulapka-procent-procent", domain="matematyka", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: podwyżka i obniżka",
         prompt=("Cenę podniesiono o 30%, a potem obniżono o 30%. Jaka jest cena końcowa względem początkowej? "
                 "Podaj procent. Format: `Cena: <liczba>% pierwotnej`."),
         max_tokens=350,
         evaluator=has_num(91, 0.01, ["91", "nie wróci", " straty", "9%"]),
         expect="91% pierwotnej (1,3 · 0,7 = 0,91) — czyli 9% straty.")
]


def fill() -> None:
    register(_T)
