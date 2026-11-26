"""rx-u-równoważność-automatow — Regex: dlaczego dwa silniki dają różne wyniki

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-u-równoważność-automatow", domain="regex", difficulty=5,
             title="Regex: dlaczego dwa silniki dają różne wyniki",
             prompt=(
                 "Ten sam wzorzec i ten sam tekst dają różne dopasowania w dwóch bibliotekach. "
                 "Opisz przyczyny wynikające z budowy silników."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["cofani", "backtracking", "zachłann"],
                 ["automat", "deterministyczn", "nfa", "dfa"],
                 ["lewa", "najdłuższ", "pierwsz", "zachłann"],
                 ["dialekt", "składni", "rozszerzen", "wariant"],
                 ["uni", "unicode", "ascii", "kodowan"],
                 ["kotwic", "flag", "tryb", "opcj"],
             ]),
             solution=(
                 "Pierwsza różnica to budowa silnika: jedne używają COFANIA (backtracking) i "
                 "zwracają pierwsze dopasowanie w kolejności prób, inne przetwarzają tekst "
                 "AUTOMATEM w czasie liniowym i mogą zwrócić inny, równoważnie poprawny fragment. "
                 "Druga: kierunek przeglądania — od LEWEJ strony pada inna decyzja o tym, co jest "
                 "NAJDŁUŻSZYM dopasowaniem. Trzecia: DIALEKT i dostępne ROZSZERZENIA składni "
                 "(grup atomowych, lookbehind) — biblioteka, która ich nie zna, potraktuje je "
                 "dosłownie. Czwarta: obsługa UNICODE i klasy znaków — ASCII kontra pełny zbiór "
                 "zmienia wynik dla liter spoza podstawowego zakresu. Piąta: KOTWICE, flagi i tryby "
                 "mają różne nazwy i różne domyślne wartości."
             ),
             expect="Backtracking vs automat, kierunek, dialekt, Unicode, flagi.")
]


def fill() -> None:
    register(_T)
