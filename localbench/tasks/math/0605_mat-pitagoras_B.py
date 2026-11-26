"""mat-pitagoras — Matematyka: twierdzenie Pitagorasa

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-pitagoras", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: twierdzenie Pitagorasa",
         prompt=("Prostokąt ma przekątną 10 i jeden bok 6. Ile wynosi drugi bok? Format: `Bok: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(8, 1e-6, ["bok", "pita"]),
         expect="Bok: 8 (6-8-10).")
]


def fill() -> None:
    register(_T)
