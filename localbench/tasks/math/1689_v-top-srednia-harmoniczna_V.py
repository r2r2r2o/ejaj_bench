"""v-top-srednia-harmoniczna — Matematyka: średnia prędkość na trzech odcinkach

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-srednia-harmoniczna", domain="matematyka", difficulty=4,
             title="Matematyka: średnia prędkość na trzech odcinkach",
             prompt=(
                 "Kierowca przejechał trzy RÓWNE odcinki trasy z prędkościami 12, 20 i 30 km/h. "
                 "Jaka była średnia prędkość całej podróży? Format: `Średnia: <liczba> km/h`"
             ),
             max_tokens=450,
             evaluator=number_is(18),
             expect="18 km/h. Średnia harmoniczna: 3/(1/12 + 1/20 + 1/30) = 3/(5/60 + 3/60 + 2/60) "
                    "= 3/(10/60) = 18. Wynik NIE występuje w treści — trzeba go policzyć. "
                    "Pułapka: średnia arytmetyczna 20,67 km/h jest błędna, bo odcinki zajmują "
                    "różny czas.",
             solution="Średnia harmoniczna: 3/(1/12 + 1/20 + 1/30) = 3/(5/60 + 3/60 + 2/60) "
                      "= 3/(10/60) = 3·6 = 18 km/h. Średnia: 18 km/h")
]


def fill() -> None:
    register(_T)
