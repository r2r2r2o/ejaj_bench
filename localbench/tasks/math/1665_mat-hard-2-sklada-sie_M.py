"""mat-hard-2-sklada-sie — Matematyka: wzrost i spadek o ten sam procent

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-hard-2-sklada-sie", domain="matematyka", difficulty=3,
             title="Matematyka: wzrost i spadek o ten sam procent",
             prompt=("Cena akcji wzrosła o 25%, a potem spadła o 25%. O ile procent zmieniła się "
                     "cena względem początkowej? Podaj wynik ze znakiem (np. -10 dla spadku o 10%)."),
             max_tokens=400,
             evaluator=number_is(-6.25, tol=0.05),
             expect="−6,25%. 100 × 1,25 = 125; 125 × 0,75 = 93,75. Spadek o 6,25%, nie powrót "
                    "do 100 — bo 25% liczone jest od większej podstawy.",
             solution="Start 100. Po wzroście 125. Spadek 25% od 125 to 31,25, więc zostaje 93,75. "
                      "Zmiana: (93,75 − 100)/100 = −6,25%. Procenty nie są symetryczne, bo mają "
                      "różne podstawy.")
]


def fill() -> None:
    register(_T)
