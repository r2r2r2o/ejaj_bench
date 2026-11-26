"""ps-v-obiekt-a-tekst — PowerShell: obiekt a tekst w potoku (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ps-v-obiekt-a-tekst', domain='powershell',
             difficulty=4,
             tags=['statyczna'],
             title='PowerShell: obiekt a tekst w potoku (V)',
             prompt='Polecenie zwraca jedną wartość przy jednym elemencie i tablicę przy wielu, a porównanie zachowuje się różnie. Co decyduje o wyniku i jak wymusić stały typ?',
             max_tokens=950,
             evaluator=must_have([
                 ['obiekt', 'obiektu'],
                 ['potok', 'pipeline'],
                 ['opakowuje wynik', 'opakowanie', '@() opakowuje'],
                 ['operator @()', '[array]', 'rzutowanie'],
             ]),
             solution='PowerShell przesyła POTOKIEM OBIEKTY, a nie tekst. Gdy polecenie zwraca JEDEN element, wynikiem jest ten obiekt; gdy wiele — TABLICA. Stąd porównania i właściwości zachowują się inaczej: dla jednego obiektu `.Count` może nie istnieć, a porównanie działa na obiekcie, nie na kolekcji. Wymuszenie stałego typu: operator @() opakowuje wynik w TABLICĘ zawsze, a [array] robi to samo przez RZUTOWANIE. Zasada: jeśli wynik ma być kolekcją, zawsze opakowuj w @(...), zwłaszcza przy potokach, które mogą zwrócić zero, jeden albo wiele elementów. Drugi nawyk: liczyć przez @(...).Count, nie przez .Count na gołym wyniku.',
             expect='PowerShell przesyła POTOKIEM OBIEKTY, a nie tekst.')
]


def fill() -> None:
    register(_T)
