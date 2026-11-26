"""crypto-crt — Kryptografia: chińskie twierdzenie o resztach

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="crypto-crt", domain="kryptografia", difficulty=3, lang="pl",
         title="Kryptografia: chińskie twierdzenie o resztach",
         prompt=("Znajdź najmniejszą nieujemną liczbę x taką, że x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7). "
                 "Format: `x = <liczba>`."),
         max_tokens=400,
         evaluator=has_num(23, 1e-9, ["x"]),
         expect="x = 23 (23 mod 3 = 2, mod 5 = 3, mod 7 = 2).")
]


def fill() -> None:
    register(_T)
