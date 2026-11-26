"""v-top-zarowka — Logika: żarówka i dzielniki (ekstremalne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-zarowka", domain="logika", difficulty=4,
             title="Logika: żarówka i dzielniki (ekstremalne)",
             prompt=(
                 "W korytarzu jest 100 żarówek, wszystkie zgaszone. Przechodzi 100 osób: "
                 "osoba k zmienia stan każdej żarówki, której numer jest podzielny przez k. "
                 "Ile żarówek świeci się na końcu?"
             ),
             max_tokens=700,
             evaluator=number_is(10),
             expect="10. Żarówka n zmienia stan tyle razy, ile ma dzielników. Świeci się, gdy "
                    "liczba dzielników jest nieparzysta — a to zachodzi tylko dla KWADRATÓW: "
                    "1, 4, 9, 16, 25, 36, 49, 64, 81, 100.",
             solution="Świeci: 10")
]


def fill() -> None:
    register(_T)
