"""mat-hard-1-zakup — Matematyka: dwa rabaty to nie ich suma

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-hard-1-zakup", domain="matematyka", difficulty=3,
             title="Matematyka: dwa rabaty to nie ich suma",
             prompt=("Cena katalogowa to 240 zł. Klient dostaje rabat 20%, a potem na już obniżoną "
                     "cenę kolejne 15%. Ile zapłaci? Uwaga: 35% rabatu da inną kwotę — policz "
                     "poprawnie i podaj wynik w złotych."),
             max_tokens=350,
             evaluator=number_is(163.2, tol=0.05),
             expect="163,20 zł. 240 × 0,8 = 192; 192 × 0,85 = 163,20. Rabat „35%” dałby 156 zł — "
                    "i to jest pułapka: dwa rabaty składają się mnożnikowo, nie addytywnie.",
             solution="240 × 0,80 = 192 zł po pierwszym rabacie. 192 × 0,85 = 163,20 zł po drugim. "
                      "Składanie rabatów jest mnożeniem (0,8 × 0,85 = 0,68, czyli efektywnie 32%, "
                      "a nie 35%).")
]


def fill() -> None:
    register(_T)
