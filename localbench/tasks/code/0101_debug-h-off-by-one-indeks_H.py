"""debug-h-off-by-one-indeks — Debug: pętla gubi ostatni element (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-h-off-by-one-indeks", domain="debug", difficulty=3, tags=["edge", "statyczna"],
             title="Debug: pętla gubi ostatni element (hard)",
             prompt=(
                 "Pętla `for i in range(len(xs) - 1)` nie przetwarza ostatniego elementu. Jak "
                 "rozpoznać ten wzorzec i gdzie jeszcze się pojawia?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['górna granica', 'gorna granica', 'granica otwarta', 'wyłączny', 'wylaczny', 'exclusive'],
                 ['o jeden', 'jeden element', 'jeden indeks', 'za wcześnie', 'za wczesnie'],
                 ['enumerate', 'zip', 'bez indeksu', 'iterator', 'iteracja po elementach'],
                 ['len(xs)', 'len(', 'pełna długość', 'pelna dlugosc', 'bez odejmowania'],
             ]),
             solution=(
                 "`len(xs) - 1` kończy pętlę o JEDEN indeks za wcześnie — to klasyczny "
                 "OFF-BY-ONE: przy `range` potrzebujesz `len(xs)`, bo górna granica jest "
                 "otwarta. Ten sam wzorzec pojawia się przy `xs[i - 1]`, przy wycinaniu "
                 "`[:-1]` (świadome pominięcie OSTATNIEGO) i przy dzieleniu przedziałów. "
                 "Najczęściej lepiej w ogóle nie liczyć INDEKSÓW: `enumerate`/`zip`."
             ),
             expect="len(xs)-1 gubi ostatni element (range jest otwarty); lepiej enumerate/zip.")
]


def fill() -> None:
    register(_T)
