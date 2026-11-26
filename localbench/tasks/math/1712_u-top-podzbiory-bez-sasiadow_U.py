"""u-top-podzbiory-bez-sasiadow — Algorytmika: podzbiory bez dwóch kolejnych liczb

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-podzbiory-bez-sasiadow", domain="algorytmika", difficulty=5,
             title="Algorytmika: podzbiory bez dwóch kolejnych liczb",
             prompt=(
                 "Ile podzbiorów zbioru {1, 2, ..., 12} NIE zawiera dwóch liczb kolejnych? "
                 "Format: `Podzbiorów: <liczba>`"
             ),
             max_tokens=450,
             evaluator=number_is(377),
             expect="377. Ciąg Fibonacciego: f(n) = f(n−1) + f(n−2), z f(1) = 2 (pusty i {1}) "
                    "oraz f(2) = 3. Dla n = 12 daje 377. Pułapka: 2^12 = 4096 (bez warunku) "
                    "albo 233 (przesunięty indeks).",
             solution="Podzbiorów: 377")
]


def fill() -> None:
    register(_T)
