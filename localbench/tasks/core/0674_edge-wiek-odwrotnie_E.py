"""edge-wiek-odwrotnie — Pułapka: ile lat ma siostra

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="edge-wiek-odwrotnie", domain="logika", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: ile lat ma siostra",
         prompt=("Gdy miałem 6 lat, moja siostra miała połowę mojego wieku. Teraz mam 40 lat. Ile ma siostra? "
                 "Format: `Siostra: <liczba> lat`."),
         max_tokens=250,
         evaluator=has_num(37, 1e-9, ["lat", "37"]),
         expect="Siostra: 37 lat — różnica wieku to 3 lata i jest stała (nie 20!).")
]


def fill() -> None:
    register(_T)
