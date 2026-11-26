"""mat-procent-odwrotny — Matematyka: procent odwrotny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-procent-odwrotny", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: procent odwrotny",
         prompt=("Cena po podwyżce o 20% wynosi 96 zł. Jaka była cena przed podwyżką? "
                 "Format: `Cena: <kwota> zł`."),
         max_tokens=250,
         evaluator=has_num(80, 0.001, ["zł", "zl", "cena"]),
         expect="Cena: 80 zł (x·1,2 = 96 → x = 80).")
]


def fill() -> None:
    register(_T)
