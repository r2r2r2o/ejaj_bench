"""hurtownia-u-obrazenia-wolumenowe — Hurtownia: snapshot stanu magazynu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-u-obrazenia-wolumenowe", domain="hurtownia", difficulty=5, tags=["statyczna"],
             title="Hurtownia: snapshot stanu magazynu (ultra hard)",
             prompt=(
                 "Potrzebujesz raportu stanu magazynu na koniec każdego dnia oraz możliwości "
                 "policzenia średniego stanu w miesiącu. Opisz model, ziarno i pułapki sumowania."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ['snapshot', 'migawk', 'okresow', 'okresowy', 'periodic'],
                 ['jeden wiersz', 'jedna migawka', 'jedną migawkę', 'jedna migawka na dobę'],
                 ['semi-addytywn', 'semi addytywn', 'semi-addytywn', 'semialdd', 'niesumowaln'],
                 ['sumować po produktach', 'sumowac po produktach', 'po produktach'],
                 ['avg', 'uśredniamy', 'usredniamy', 'średnia ze stanów', 'srednia ze stanow'],
                 ['ostatni dzień', 'ostatnim dniu', 'koniec okresu', 'koniec miesiaca', 'koniec miesiąca'],
             ]),
             solution=(
                 "To snapshot okresowy (periodic snapshot) ze stanem na koniec dnia; ziarno = "
                 "dzień × produkt × magazyn, jedna migawka na dobę. Miara stanu jest "
                 "semi-addytywna: NIE WOLNO sumować jej po dniach (wyszłaby bzdura), wolno "
                 "sumować po produktach w jednym dniu. Średni stan w miesiącu liczy się jako "
                 "średnia ze stanów dziennych (AVG), a stan „na koniec miesiąca” bierze "
                 "OSTATNI dzień okresu, nie sumę."
             ),
             expect="Snapshot dzienny, miara semi-addytywna; AVG po dniach, koniec okresu = ostatni dzień.")
]


def fill() -> None:
    register(_T)
