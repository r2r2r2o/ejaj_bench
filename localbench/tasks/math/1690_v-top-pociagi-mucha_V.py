"""v-top-pociagi-mucha — Matematyka: mucha między dwoma pociągami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-pociagi-mucha", domain="matematyka", difficulty=4,
             title="Matematyka: mucha między dwoma pociągami",
             prompt=(
                 "Dwa pociągi jadą naprzeciw siebie po tym samym torze, dzieli je 300 km. "
                 "Prędkości: 60 km/h i 90 km/h. W chwili startu mucha leci z pierwszego pociągu "
                 "z prędkością 120 km/h w stronę drugiego, zawraca natychmiast i leci w kółko, "
                 "aż pociągi się zderzą. Ile kilometrów przeleci mucha? Format: `Mucha: <liczba> km`"
             ),
             max_tokens=400,
             evaluator=number_is(240),
             expect="240 km. Trik: nie sumujemy nieskończonego szeregu, liczymy CZAS do zderzenia. "
                    "Pociągi zbliżają się z prędkością 150 km/h, więc spotkanie po 300/150 = 2 h. "
                    "Mucha leci 2 h · 120 km/h = 240 km.",
             solution="Mucha: 240 km")
]


def fill() -> None:
    register(_T)
