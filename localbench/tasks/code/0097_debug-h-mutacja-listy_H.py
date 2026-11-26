"""debug-h-mutacja-listy — Debug: mutacja listy podczas iteracji (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-h-mutacja-listy", domain="debug", difficulty=3, tags=["edge", "statyczna"],
             title="Debug: mutacja listy podczas iteracji (hard)",
             prompt=(
                 "Kod: `for x in lista: if x < 0: lista.remove(x)` pomija część "
                 "ujemnych elementów.\n"
                 "a) Dlaczego?\n"
                 "b) Podaj dwie poprawki.\n"
                 "c) Dlaczego to nie jest błąd interpretera?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["indeks", "index", "przesuw", "przesun"],
                 ["lista składan", "list comprehension", "kopi", "[:]", "filtruj"],
                 ["iterator", "iterator", "wskaźnik", "wskaznik"],
                 ["zachowanie", "zgodne", "specyfikacj", "oczekiwan"],
             ]),
             solution=(
                 'a) Usunięcie elementu przesuwa pozostałe w lewo, a iterator trzyma '
                 'indeks — następny element „przeskakuje” niezauważony.\n'
                 'b) Poprawki: (1) iterować po kopii `for x in lista[:]`, (2) zbudować '
                 'nową listę: `lista = [x for x in lista if x >= 0]` (albo `filter`).\n'
                 'c) To nie błąd interpretera — zachowanie jest zgodne ze specyfikacją: '
                 'iterator przesuwa indeks, a usunięcie przesuwa elementy listy w lewo. '
                 'Dlatego można przewidzieć, które elementy zostaną pominięte.'
             ),
             expect="Przesunięcie indeksów; kopia albo list comprehension.")
]


def fill() -> None:
    register(_T)
