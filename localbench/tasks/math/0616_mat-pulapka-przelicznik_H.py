"""mat-pulapka-przelicznik — Edge case: jednostki i jednostki czasu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-pulapka-przelicznik", domain="matematyka", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: jednostki i jednostki czasu",
         prompt=("Pociąg jedzie 90 km/h. Ile metrów przejedzie w ciągu 4 sekund? Format: `Odległość: <liczba> m`."),
         max_tokens=350,
         evaluator=has_num(100, 0.01, ["m", "metr", "100"]),
         expect="100 m (90 km/h = 25 m/s; 25·4 = 100).")
]


def fill() -> None:
    register(_T)
