"""mat-zbior-zbior — Matematyka: zbiory

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-zbior-zbior", domain="matematyka", difficulty=3, lang="pl", title="Matematyka: zbiory",
         prompt=("W grupie 30 osób: 18 zna angielski, 15 zna niemiecki, 8 zna oba. Ile osób nie zna żadnego? "
                 "Format: `Odpowiedź: <liczba>`."),
         max_tokens=300,
         evaluator=has_num(5, 1e-9, ["5", "żadn", "zadn", "inclusion"]),
         expect="5 (30 − (18 + 15 − 8) = 5).")
]


def fill() -> None:
    register(_T)
