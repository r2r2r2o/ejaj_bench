"""prob-niezalezne-zdarzenia — Prawdopodobieństwo: niezależność i P(A∪B)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import labeled_pair_guard, prob_set

_T: list[Task] = [
    Task(key="prob-niezalezne-zdarzenia", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: niezależność i P(A∪B)",
         prompt=("P(A) = 0,5, P(B) = 0,4, zdarzenia niezależne. Podaj P(A∩B) oraz P(A∪B). "
                 "Format: `P(A∩B) = X, P(A∪B) = Y`."),
         max_tokens=300,
         evaluator=labeled_pair_guard(
             [(r"P\s*\(\s*A\s*[∩∧&]\s*B\s*\)", 0.2, 0.01),
              (r"P\s*\(\s*A\s*[∪∨]\s*B\s*\)", 0.7, 0.01)],
             prob_set([0.2, 0.7])),
         expect="P(A∩B) = 0,2 (iloczyn), P(A∪B) = 0,7 (0,5+0,4−0,2).")
]


def fill() -> None:
    register(_T)
