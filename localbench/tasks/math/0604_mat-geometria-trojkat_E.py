"""mat-geometria-trojkat — Matematyka: pole trójkąta

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-geometria-trojkat", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: pole trójkąta",
         prompt=("Trójkąt ma boki 13, 14, 15. Ile wynosi jego pole? Format: `Pole: <liczba>`."),
         max_tokens=350,
         evaluator=has_num(84, 1e-6, ["pole", "heron", "84"]),
         expect="Pole: 84 (wzór Herona, p = 21, √(21·8·7·6) = 84).")
]


def fill() -> None:
    register(_T)
