"""algorytmika-u-heurystyka-nie-gwarancja — Algorytmika: heurystyka bez gwarancji (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='algorytmika-u-heurystyka-nie-gwarancja', domain='algorytmika',
             difficulty=5,
             tags=[],
             title='Algorytmika: heurystyka bez gwarancji (U)',
             prompt='Algorytm heurystyczny daje dobre wyniki na testach i nie ma gwarancji jakości. Jak uczciwie ocenić taki algorytm i kiedy można go użyć?',
             max_tokens=1100,
             evaluator=must_have([
                 ['górnej granicy', 'gornej granicy', 'rozwiązanie referencyjne', 'rozwiazanie referencyjne'],
                 ['reprezentatywnych', 'instancjach', 'rozkład wyników', 'rozklad wynikow'],
                 ['dolna granica', 'dolnej granicy', 'dolna granica', 'optymaln'],
                 ['najgorszy przypadek', 'najgorszym', 'ryzyko gorszej'],
             ]),
             solution='Heurystyka nie ma GÓRNEJ GRANICY błędu, więc jej jakość trzeba zmierzyć na reprezentatywnych INSTANCJACH, a nie na kilku wygodnych przykładach. Uczciwa ocena: policzyć stosunek do rozwiązania referencyjnego (albo OPTYMALNEGO na małych instancjach) i podać rozkład wyników z NAJGORSZYM przypadkiem, nie tylko średnią. Warto też znać DOLNĄ GRANICĘ problemu, żeby wiedzieć, ile jest do wygrania. Użycie: tylko tam, gdzie ryzyko gorszej odpowiedzi jest zaakceptowane biznesowo, albo jako krok wstępny przed dokładnym rozwiązaniem. Zasada: gwarancja to inna informacja niż dobre wyniki na testach — w systemach krytycznych liczy się najgorszy przypadek, a nie średnia.')
]


def fill() -> None:
    register(_T)
