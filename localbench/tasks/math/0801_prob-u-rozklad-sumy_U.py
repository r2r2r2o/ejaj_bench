"""prob-u-rozklad-sumy — Probabilistyka: rozkład sumy zamiast iloczynu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prob-u-rozklad-sumy', domain='probabilistyka',
             difficulty=5,
             tags=[],
             title='Probabilistyka: rozkład sumy zamiast iloczynu (U)',
             prompt='Zmienna jest sumą stu niezależnych składowych o rozkładzie jednostajnym. Ktoś mnoży prawdopodobieństwa składowych, żeby dostać prawdopodobieństwo sumy. Co jest źle i jakie jest poprawne podejście?',
             max_tokens=1100,
             evaluator=must_have([
                 ['sum', 'sumy'],
                 ['spójnikiem', 'spojnikiem', 'wszystkie naraz', 'różne konstrukcje', 'rozne konstrukcje'],
                 ['splot', 'konwolucj', 'normalnego', 'normaln'],
                 ['wariancji', 'wariancja', 'średnią', 'srednia'],
             ]),
             solution='Iloczyn prawdopodobieństw opisuje zdarzenia połączone spójnikiem „i” (wszystkie naraz), a suma to zdarzenie „albo” — to różne konstrukcje, więc MNOŻENIE prawdopodobieństw składowych dla SUMY jest błędem. Poprawne podejście: wyznaczyć ROZKŁAD SUMY — przez SPLOT (konwolucję) rozkładów składowych albo, przy wielu niezależnych składowych, skorzystać z twierdzenia GRANICZNEGO: suma dąży do rozkładu NORMALNEGO, więc wystarczy znać średnią i wariancję (te dla sumy niezależnych zmiennych się dodają). Dla stu składowych APROKSYMACJA normalna jest zwykle bardzo dobra, a dokładny rozkład wylicza się splotem. Zasada: pytanie „suma” wymaga rozkładu sumy, a nie iloczynu prawdopodobieństw.')
]


def fill() -> None:
    register(_T)
