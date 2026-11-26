"""u-top-monty-hall — Probabilistyka: Monty Hall (zmiana czy pozostanie)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-monty-hall", domain="probabilistyka", difficulty=4,
             title="Probabilistyka: Monty Hall (zmiana czy pozostanie)",
             prompt=(
                 "Trzy drzwi, samochód jest jednakowo prawdopodobny za każdymi. Wybierasz drzwi 1. "
                 "Prowadzący zna położenie samochodu, zawsze otwiera inne drzwi z kozą i "
                 "zawsze proponuje zmianę. Jeśli ma dwie możliwości, wybiera między nimi "
                 "równomiernie losowo. Otworzył drzwi 3 i proponuje zmianę na drzwi 2. "
                 "Jakie jest prawdopodobieństwo wygranej, jeśli ZMIENISZ wybór? Podaj w procentach. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(66.67, tol=0.05),
             expect="66,67% (2/3). Prowadzący nie otwiera drzwi losowo — jego wybór jest "
                    "uwarunkowany wiedzą, więc prawdopodobieństwo „skleja się” na pozostałych "
                    "drzwiach. Pozostanie daje 1/3 = 33,33%.",
             solution="P: 66.67%")
]


def fill() -> None:
    register(_T)
