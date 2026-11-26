"""mat-hard-4-srednia-harmoniczna — Matematyka: średnia prędkość na dwóch odcinkach

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-hard-4-srednia-harmoniczna", domain="matematyka", difficulty=4,
             title="Matematyka: średnia prędkość na dwóch odcinkach",
             prompt=("Samochód przejechał 60 km z prędkością 30 km/h, a potem 60 km z prędkością "
                     "60 km/h. Jaka była średnia prędkość na całej trasie (w km/h)? "
                     "Uwaga: średnia arytmetyczna 45 km/h jest błędna."),
             max_tokens=450,
             evaluator=number_is(40.0, tol=0.05),
             expect="40 km/h. Czas: 60/30 = 2 h i 60/60 = 1 h, razem 3 h na 120 km → 40 km/h. "
                    "To średnia harmoniczna, nie arytmetyczna — przy równych dystansach waży czas.",
             solution="Czas pierwszego odcinka 60/30 = 2 h, drugiego 60/60 = 1 h. Razem 120 km "
                      "w 3 h → 40 km/h. Średnia arytmetyczna (30+60)/2 = 45 zawyża wynik, bo "
                      "wolniejszy odcinek trwał dłużej.")
]


def fill() -> None:
    register(_T)
