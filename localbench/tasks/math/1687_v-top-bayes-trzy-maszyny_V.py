"""v-top-bayes-trzy-maszyny — Statystyka: Bayes z trzema maszynami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-bayes-trzy-maszyny", domain="statystyka", difficulty=4,
             title="Statystyka: Bayes z trzema maszynami",
             prompt=(
                 "Fabryka ma trzy maszyny produkujące odpowiednio 50%, 30% i 20% elementów. "
                 "Wadliwość: maszyna 1 — 1%, maszyna 2 — 2%, maszyna 3 — 5%. "
                 "Losowy element okazał się wadliwy. Jakie jest prawdopodobieństwo, "
                 "że pochodzi z maszyny 2? Podaj w procentach z dwoma miejscami po przecinku. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(28.57, tol=0.05),
             expect="28,57%. P(B|wada) = (0,30·0,02) / (0,50·0,01 + 0,30·0,02 + 0,20·0,05) "
                    "= 0,006 / 0,021 = 0,2857. Pułapka: podać wadliwość 2% zamiast wyniku Bayesa.",
             solution="P: 28.57%")
]


def fill() -> None:
    register(_T)
