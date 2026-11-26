"""prob-bayes-choroba — Prawdopodobieństwo: twierdzenie Bayesa

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-bayes-choroba", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: twierdzenie Bayesa",
         prompt=("Choroba występuje u 1% populacji. Test wykrywa ją u 99% chorych i daje fałszywie dodatni "
                 "u 5% zdrowych. Pacjent ma wynik dodatni — jakie jest prawdopodobieństwo, że jest chory? "
                 "Format: `P(choroba|+) = <liczba lub ułamek>`."),
         max_tokens=550,
         evaluator=prob_set([1 / 6], ["1/6"]),
         expect="P = 1/6 ≈ 16,7% (0,01·0,99 / (0,01·0,99 + 0,99·0,05) = 0,0099/0,0594).")
]


def fill() -> None:
    register(_T)
