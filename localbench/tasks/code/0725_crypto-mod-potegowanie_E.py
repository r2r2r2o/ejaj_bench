"""crypto-mod-potegowanie — Kryptografia: potęgowanie modularne

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="crypto-mod-potegowanie", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: potęgowanie modularne",
         prompt="Oblicz 2¹² mod 13. Format: `Wynik: <liczba>`.",
         max_tokens=350,
         evaluator=has_num(1, 1e-9, ["wynik", "mod"]),
         expect="Wynik: 1 (2¹² = 4096 = 315·13 + 1).")
]


def fill() -> None:
    register(_T)
