"""mac-u-macierz-odwrotna-nie-istnieje — Macierze: odwracanie macierzy osobliwej (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='mac-u-macierz-odwrotna-nie-istnieje', domain='macierze',
             difficulty=5,
             tags=[],
             title='Macierze: odwracanie macierzy osobliwej (U)',
             prompt='Układ równań ma nieskończenie wiele rozwiązań, a program obliczający macierz odwrotną zwraca ogromne liczby i „rozwiązanie”, które nie spełnia równań. Co się dzieje i jak wykryć problem?',
             max_tokens=1100,
             evaluator=must_have([
                 ['wyznacznik', 'det', 'osobliw'],
                 ['zer', 'blisk', 'prawie zer', 'numeryczn', 'numeryczne'],
                 ['rzad', 'rząd', 'ranga'],
                 ['warunek', 'uwarunkowan', 'błąd', 'reszt', 'sprawdz'],
             ]),
             solution='Macierz jest OSOBLIWA (WYZNACZNIK równy zeru), więc odwrotność nie istnieje, a układ ma nieskończenie wiele rozwiązań. Program nie zgłasza błędu, bo numerycznie wyznacznik jest BLISKI zera, ale nie dokładnie zerowy — dzielenie przez taką wartość daje ogromne liczby i wynik wygląda „poważnie”, choć nie spełnia równań. Wykrycie: policzyć RZĄD macierzy (rząd mniejszy od wymiaru = osobliwość) i sprawdzić, czy wynik spełnia układ w granicach błędu (RESZTA). Druga miara to WSKAŹNIK UWARUNKOWANIA: duża liczba oznacza, że drobne zaburzenia danych powodują ogromne zmiany rozwiązania, więc wynikowi nie można ufać. Praktyka: zamiast odwracać macierz, rozwiązać układ metodą z rozkładem (LU z pivotem, QR) i sprawdzić zakres rzędu — to tańsze i stabilniejsze.')
]


def fill() -> None:
    register(_T)
