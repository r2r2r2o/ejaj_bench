"""edge-przelanie — Zagadka: przelewanie wody

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="edge-przelanie", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Zagadka: przelewanie wody",
         prompt=("Masz naczynia 3 l i 5 l oraz nieograniczone źródło wody. Jak odmierzyć dokładnie 4 l? "
                 "Podaj sekwencję kroków (minimalną liczbę przelewań)."),
         max_tokens=400,
         evaluator=kw([("napelnij 5", ["5l", "pięć", "piec", "5 l"]), ("przelej do 3", ["3l", "trzy", "3 l"]),
                       ("wylej 3", ["wylej", "odlej", "pust"]), ("przelej 2", ["2 l", "2l", "dwa"]),
                       ("uzupełnij 5", ["uzupełnij", "uzupelnij", "napełnij", "napelnij", "dolej"])]),
         expect="1) napełnij 5 l; 2) przelej z 5 do 3 (zostaje 2 l w 5); 3) wylej 3 l; 4) przelej 2 l z 5 do 3 "
                "(w 3 jest 2 l, w 5 pusto); 5) napełnij 5 l; 6) dolej z 5 do 3 (brakuje 1 l) → w 5 zostają 4 l.")
]


def fill() -> None:
    register(_T)
