"""u-top-jozefat-100 — Algorytmika: Józefat z 100 osobami i krokiem 7

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-jozefat-100", domain="algorytmika", difficulty=4,
             title="Algorytmika: Józefat z 100 osobami i krokiem 7",
             prompt=(
                 "100 osób w kręgu. Eliminujemy co 7. osobę, licząc dalej od następnej. "
                 "Który numer (liczony od 1) przeżyje? Format: `Ocalały: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(50),
             expect="50. Rekurencja J(n,k) = (J(n−1,k) + k) mod n z J(1,k) = 0; dla (100, 7) "
                    "daje 49 w indeksie zerowym, czyli 50 w numeracji od 1. "
                    "Pułapka: liczenie „ręcznie” na kartce myli się przy ~30. osobie.",
             solution="Ocalały: 50")
]


def fill() -> None:
    register(_T)
