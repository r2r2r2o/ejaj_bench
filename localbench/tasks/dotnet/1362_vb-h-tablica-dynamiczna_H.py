"""vb-h-tablica-dynamiczna — VB.NET: powiększanie tablicy a kolekcja

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-h-tablica-dynamiczna", domain="vbnet", difficulty=3, tags=["edge", "statyczna"],
             title="VB.NET: powiększanie tablicy a kolekcja",
             prompt=(
                 "Tablica ma stały rozmiar. Wyjaśnij, jak dodać do niej element i czym różni się "
                 "to od kolekcji dynamicznej."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["redim", "redim preserve"],
                 ["list(of", "kolekcj"],
                 ["kopiowan", "nowa tablica", "realokacj"],
                 ["preserve", "zachow"],
             ]),
             solution=(
                 "Dodanie elementu wymaga utworzenia NOWEJ TABLICY o większym rozmiarze i "
                 "SKOPIOWANIA zawartości — w VB służy do tego `ReDim Preserve`, które robi realokację "
                 "i KOPIOWANIE. Bez `Preserve` zawartość zostaje wyzerowana, więc to najczęstsza "
                 "pomyłka. Kolekcja dynamiczna, np. `List(Of T)`, robi to samo wewnątrz, ale "
                 "amortyzowanie (podwajanie pojemności), więc seria dodawań jest liniowa, a nie "
                 "kwadratowa. Do częstych zmian rozmiaru zawsze kolekcja, nie tablica."
             ),
             expect="ReDim Preserve kopiuje do nowej tablicy; List(Of T) amortyzuje.")
]


def fill() -> None:
    register(_T)
