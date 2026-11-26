"""regex-u-katastroficzne-cofanie — Regex: katastroficzne cofanie się (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='regex-u-katastroficzne-cofanie', domain='regex',
             difficulty=5,
             tags=[],
             title='Regex: katastroficzne cofanie się (U)',
             prompt='Wyrażenie zagnieżdżone z kwantyfikatorami działa na krótkich tekstach, a na dłuższych zawiesza aplikację. Wyjaśnij mechanizm i podaj dwie poprawki.',
             max_tokens=1100,
             evaluator=must_have([
                 ['cofani', 'backtracking', 'cofa'],
                 ['wykładnicz', 'wykladnicz', '2^n', 'eksponenc'],
                 ['zagnieżdżon', 'zagniezdzon', 'kwantyfikator'],
                 ['atomow', 'possessive', 'klas', 'negacj', 'uporz'],
             ]),
             solution='Silnik cofa się (BACKTRACKING) po wszystkich możliwych podziałach tekstu. Przy ZAGNIEŻDŻONYCH KWANTYFIKATORACH (np. (a+)+) liczba kombinacji rośnie WYKŁADNICZO z długością tekstu — stąd zawieszenie na dłuższych danych. Poprawki: (1) usunąć zagnieżdżenie przez KLASĘ NEGACJI albo zmianę struktury, żeby każdy znak był testowany raz; (2) użyć kwantyfikatorów ATOMOWYCH (possessive) albo grup bez cofania, a w silnikach, które to wspierają — trybu liniowego. Trzecia droga: ograniczyć długość danych wejściowych i dodać limit czasu. Zasada: wyrażenie, które „działa na przykłądzie”, może być katastrofalne na danych produkcyjnych — testować na długich, powtarzalnych tekstach.')
]


def fill() -> None:
    register(_T)
