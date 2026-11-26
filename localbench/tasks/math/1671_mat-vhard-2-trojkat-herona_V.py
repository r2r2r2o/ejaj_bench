"""mat-vhard-2-trojkat-herona — Matematyka: pole trójkąta bez wysokości

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-vhard-2-trojkat-herona", domain="matematyka", difficulty=4,
             title="Matematyka: pole trójkąta bez wysokości",
             prompt=("Trójkąt ma boki 13, 14 i 15 cm. Oblicz jego pole (cm²). "
                     "Podaj wynik bez jednostek."),
             max_tokens=450,
             evaluator=number_is(84.0, tol=0.05),
             expect="84 cm². p = (13+14+15)/2 = 21; pole = √(21·8·7·6) = √7056 = 84. "
                    "Pułapka: szukanie wysokości na siłę albo pomylenie wzoru Herona "
                    "(p zamiast połowy obwodu).",
             solution="Połowa obwodu p = (13+14+15)/2 = 21. Wzór Herona: √(21·(21−13)·(21−14)·(21−15)) "
                      "= √(21·8·7·6) = √7056 = 84 cm².")
]


def fill() -> None:
    register(_T)
