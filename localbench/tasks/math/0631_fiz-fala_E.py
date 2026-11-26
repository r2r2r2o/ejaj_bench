"""fiz-fala — Fizyka: fala i częstotliwość

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-fala", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: fala i częstotliwość",
         prompt=("Fala ma długość 0,5 m i częstotliwość 440 Hz. Ile wynosi prędkość rozchodzenia? "
                 "Format: `v = <liczba> m/s`."),
         max_tokens=300,
         evaluator=has_num(220, 0.01, ["m/s", "v", "220"]),
         expect="v = 220 m/s (v = λf).")
]


def fill() -> None:
    register(_T)
