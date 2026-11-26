"""vec-prostopadlosc — Wektory: dobór parametru (prostopadłość)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="vec-prostopadlosc", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: dobór parametru (prostopadłość)",
         prompt=("Dla jakiego k wektory u = [2, k, 3] i v = [1, 2, −1] są prostopadłe? "
                 "Format: `k = <liczba>`."),
         max_tokens=300,
         evaluator=has_num(0.5, 1e-9, ["k", "0,5", "1/2"]),
         expect="k = 0,5 (u·v = 2 + 2k − 3 = 0).")
]


def fill() -> None:
    register(_T)
