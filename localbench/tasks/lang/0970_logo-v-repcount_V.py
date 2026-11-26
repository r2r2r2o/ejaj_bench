"""logo-v-repcount — Logo: repcount a licznik pętli (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='logo-v-repcount', domain='logo',
             difficulty=4,
             tags=[],
             title='Logo: repcount a licznik pętli (V)',
             prompt='W pętli powtórzenia żółw ma rysować odcinki o długości równej numerowi powtórzenia, ale rysuje zawsze ten sam. Co jest nie tak i jak to poprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['repcount', 'repcouncie', 'licznik'],
                 ['repeat'],
                 ['stał', 'stala', 'tej samej', 'nie zmienia'],
                 ['razy', 'mnoż', 'mnoz', '*', 'pomnoż', 'pomnoz'],
             ]),
             solution='W Logo numer bieżącego powtórzenia jest dostępny przez REPCOUNT i zwiększa się w każdej iteracji. Jeśli długość odcinka wychodzi zawsze taka sama, to znaczy, że ktoś użył STAŁEJ liczby zamiast repcount — albo wpisał wartość poza pętlą, przez co nie zmienia się przy kolejnych obrotach. Poprawnie: wewnątrz repeat wykonuj forward (RAZY * repcount) albo forward repcount, jeśli długość ma wynosić dokładnie tyle, ile numer powtórzenia. Wartość trzeba liczyć W ŚRODKU pętli, bo dopiero tam repcount ma właściwą wartość. Typowy błąd początkujących: policzenie długości raz przed repeat i użycie jej w całej pętli.',
             expect='W Logo numer bieżącego powtórzenia jest dostępny przez REPCOUNT i zwiększa się w każdej iteracji.')
]


def fill() -> None:
    register(_T)
