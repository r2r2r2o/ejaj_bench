"""v-top-lodz-rozum — Matematyka: łódź z prądem i pod prąd

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-lodz-rozum", domain="matematyka", difficulty=4,
             title="Matematyka: łódź z prądem i pod prąd",
             prompt=(
                 "Łódź płynie z prądem rzeki z prędkością 18 km/h względem brzegu, a pod prąd "
                 "12 km/h. Jaka jest prędkość prądu rzeki? Format: `Prąd: <liczba> km/h`"
             ),
             max_tokens=400,
             evaluator=number_is(3),
             expect="3 km/h. v + c = 18, v − c = 12, więc 2c = 6, c = 3 (v = 15). "
                    "Pułapka: średnia (18+12)/2 = 15 to prędkość łódki w stojącej wodzie, nie prądu.",
             solution="Prąd: 3 km/h")
]


def fill() -> None:
    register(_T)
