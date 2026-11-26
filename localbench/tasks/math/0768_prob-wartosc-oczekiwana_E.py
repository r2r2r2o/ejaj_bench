"""prob-wartosc-oczekiwana — Prawdopodobieństwo: wartość oczekiwana i wariancja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import labeled_pair_guard, prob_set

_T: list[Task] = [
    Task(key="prob-wartosc-oczekiwana", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: wartość oczekiwana i wariancja",
         prompt=("Rzucamy sześcienną kostką. Podaj wartość oczekiwaną E(X) i wariancję Var(X). "
                 "Format: `E = X, Var = Y`."),
         max_tokens=400,
         evaluator=labeled_pair_guard(
             [(r"(?:E\s*\(\s*X\s*\)|warto[sś]c\s+oczekiwan\w*|\bE\b)", 3.5, 0.01),
              (r"(?:Var\s*\(\s*X\s*\)|wariancj\w*|\bVar\b)", 35 / 12, 0.01)],
             prob_set([3.5, 35 / 12], [None, "35/12"])),
         expect="E = 3,5 (21/6), Var = 35/12 ≈ 2,9167.")
]


def fill() -> None:
    register(_T)
