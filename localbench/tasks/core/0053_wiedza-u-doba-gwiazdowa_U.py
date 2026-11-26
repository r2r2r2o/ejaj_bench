"""wiedza-u-doba-gwiazdowa — Wiedza: doba gwiazdowa a słoneczna (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wiedza-u-doba-gwiazdowa', domain='wiedza',
             difficulty=5,
             tags=[],
             title='Wiedza: doba gwiazdowa a słoneczna (U)',
             prompt='Dlaczego doba gwiazdowa trwa krócej niż słoneczna o około cztery minuty? Wyprowadź to z ruchu Ziemi, nie podawaj gotowej liczby.',
             max_tokens=1100,
             evaluator=must_have([
                 ['obrot', 'obraca', 'obrót'],
                 ['wokół słońca', 'wokol slonca', 'orbie', 'orbicie', 'krąży', 'krazy'],
                 ['366,24', '365,24', 'o jeden pełny obrót', 'o jeden pelny obrot'],
                 ['3 minut 56', '3 min 56', '1/366', 'trzy minuty pięćdziesiąt', 'trzy minuty piecdziesiat'],
             ]),
             solution='Doba słoneczna to czas, po którym Słońce wraca na ten sam południk. Przez ten czas Ziemia nie tylko się OBRACA, ale też przesuwa się po ORBICIE WOKÓŁ SŁOŃCA — a więc Słońce na niebie zdążyło się przesunąć i Ziemia musi obrócić się o kawałek więcej niż pełny obrót. W ciągu roku jest o jeden pełny obrót więcej niż dób słonecznych: 366,24 obrotów na 365,24 dób, czyli jedna doba gwiazdowa to 365,24/366,24 doby słonecznej. Różnica to 1/366 doby, czyli około 3 minut 56 sekund — w zaokrągleniu cztery minuty. Doba gwiazdowa liczona jest względem gwiazd, które są tak daleko, że ich kierunek się nie zmienia, więc odpowiada jednemu obrotowi w układzie inercjalnym.')
]


def fill() -> None:
    register(_T)
