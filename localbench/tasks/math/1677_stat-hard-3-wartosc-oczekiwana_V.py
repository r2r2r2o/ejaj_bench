"""stat-hard-3-wartosc-oczekiwana — Statystyka: wartość oczekiwana gry (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="stat-hard-3-wartosc-oczekiwana", domain="statystyka", difficulty=4,
             title="Statystyka: wartość oczekiwana gry (bardzo trudne)",
             prompt=("Gra: płacisz 10 zł, rzucasz kostką. Wypłata to 50 zł przy szóstce, 0 zł "
                     "w pozostałych przypadkach. Jaka jest oczekiwana wygrana netto na jedną grę "
                     "(w złotych, może być ujemna)?"),
             max_tokens=450,
             evaluator=number_is(-1.6666667, tol=0.05),
             expect="−1,67 zł. Wartość oczekiwana wypłaty: (1/6)·50 = 8,33 zł. Koszt 10 zł, więc "
                    "netto 8,33 − 10 = −1,67 zł. Pułapka: myślenie „50 zł to dużo” bez ważenia "
                    "prawdopodobieństwem.",
             solution="E[wypłata] = (1/6)·50 + (5/6)·0 = 8,33 zł. Koszt gry 10 zł, więc "
                      "E[netto] = 8,33 − 10 = −1,67 zł na grę. Gra jest nieopłacalna — tracisz "
                      "średnio 1,67 zł przy każdym rzucie.")
]


def fill() -> None:
    register(_T)
