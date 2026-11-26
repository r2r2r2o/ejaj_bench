"""crypto-euler-phi — Kryptografia: funkcja Eulera φ

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="crypto-euler-phi", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: funkcja Eulera φ",
         prompt="Ile wynosi φ(36) (liczba liczb 1..36 względnie pierwszych z 36)? Format: `phi(36) = <liczba>`.",
         max_tokens=350,
         evaluator=has_num(12, 1e-9, ["phi", "φ"], require_leading=False),
         expect="phi(36) = 12 (36·(1−1/2)·(1−1/3)).")
]


def fill() -> None:
    register(_T)
