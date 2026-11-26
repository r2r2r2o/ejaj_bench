"""u-top-hanoi-64 — Algorytmika: wieża Hanoi z 64 krążkami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-hanoi-64", domain="algorytmika", difficulty=4,
             title="Algorytmika: wieża Hanoi z 64 krążkami",
             prompt=(
                 "Ile ruchów potrzeba, aby przenieść wieżę Hanoi z 64 krążkami? Podaj DOKŁADNĄ "
                 "liczbę całkowitą (bez notacji naukowej i bez zaokrąglania). "
                 "Format: `Ruchów: <liczba>`"
             ),
             max_tokens=700,
             evaluator=number_is(18446744073709551615),
             expect="18446744073709551615 = 2^64 − 1. Zadanie sprawdza, czy model liczy na "
                    "dużych liczbach całkowitych (Python: 2**64 - 1), a nie w float — float "
                    "zgubiłby końcówkę (...551616).",
             solution="Ruchów: 18446744073709551615")
]


def fill() -> None:
    register(_T)
