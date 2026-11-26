"""u-top-urodziny-23 — Statystyka: paradoks urodzin (23 osoby)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-urodziny-23", domain="statystyka", difficulty=4,
             title="Statystyka: paradoks urodzin (23 osoby)",
             prompt=(
                 "W grupie 23 osób, jakie jest prawdopodobieństwo, że CO NAJMNIEJ dwie osoby mają "
                 "urodziny tego samego dnia (rok 365 dni, równomiernie)? Podaj w procentach "
                 "z jednym miejscem po przecinku. Format: `P: <liczba>%`"
             ),
             max_tokens=700,
             evaluator=number_is(50.7, tol=0.1),
             expect="50,7%. Liczymy dopełnienie: 1 − (365·364·…·343)/365^23 ≈ 0,5073. "
                    "Pułapka: intuicja podpowiada ~6% (23/365), ale par jest 253, nie 23.",
             solution="P: 50.7%")
]


def fill() -> None:
    register(_T)
