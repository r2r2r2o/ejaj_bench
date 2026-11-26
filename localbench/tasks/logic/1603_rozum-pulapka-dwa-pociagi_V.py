"""rozum-pulapka-dwa-pociagi — Rozumowanie: pociągi i mucha (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="rozum-pulapka-dwa-pociagi", domain="rozumowanie", difficulty=4,
             title="Rozumowanie: pociągi i mucha (bardzo trudne)",
             prompt=("Dwa pociągi jadą naprzeciw siebie: pierwszy 45 km/h, drugi 75 km/h, "
                     "dzieli je 240 km. Mucha startuje z pierwszego pociągu z prędkością "
                     "80 km/h, leci do drugiego, zawraca i tak w kółko aż pociągi się zderzą. "
                     "Jaką łączną drogę przeleci mucha? Podaj liczbę km."),
             max_tokens=500,
             evaluator=number_is(160.0, tol=0.5),
             expect="160 km. Pociągi zbliżają się z prędkością 45+75 = 120 km/h, więc spotkają "
                    "się po 240/120 = 2 h. Mucha leci 80 km/h przez 2 h, czyli 160 km. Wynik "
                    "160 NIE występuje w treści — żadna z podanych liczb nim nie jest. "
                    "Liczenie nieskończonego szeregu daje to samo, ale jest zbyteczne.",
             solution="Pociągi zbliżają się z prędkością 45 + 75 = 120 km/h, więc czas do "
                      "zderzenia to 240/120 = 2 h. Mucha leci 80 km/h przez 2 godziny, więc "
                      "pokonuje 160 km. Szereg geometryczny daje to samo — kluczem jest "
                      "policzenie czasu, nie sumowanie drogi.")
]


def fill() -> None:
    register(_T)
