"""msbuild-h-konfiguracja-warunkowa — MSBuild: pliki wychodzą w złym katalogu po zmianie konfiguracji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-h-konfiguracja-warunkowa", domain="msbuild", difficulty=3,
             tags=["edge", "statyczna"],
             title="MSBuild: pliki wychodzą w złym katalogu po zmianie konfiguracji",
             prompt=(
                 "Projekt buduje się poprawnie w jednym trybie, a w innym wynik trafia do "
                 "niewłaściwego miejsca. Wyjaśnij, gdzie zwykle leży przyczyna, i jak to "
                 "uporządkować."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["warunk", "condition", "konfiguracj", "debug", "release", "if"],
                 ["ścieżk", "sciezk", "katalog", "wyjści", "wyjsci", "output", "artyfakt"],
                 ["właściwośc", "wlasciwosc", "property", "zmienn", "wynik", "pochodn", "złożon", "zlozon"],
                 ["jedno miejsce", "jednym miejscu", "wspóln", "wspoln", "powielon", "duplikacj", "rozjazd", "ryzyko"],
             ]),
             solution=(
                 "Przyczyna bywa dwojaka: (1) WARUNEK obejmuje tylko jedną KONFIGURACJĘ, więc w "
                 "drugiej ścieżka zostaje domyślna; (2) ŚCIEŻKA WYJŚCIOWA jest budowana z "
                 "WŁAŚCIWOŚCI, która w jednej konfiguracji jest ustawiona, a w drugiej pusta — "
                 "sklejenie daje katalog nieoczekiwany. Uporządkowanie: wyliczać ścieżki w "
                 "JEDNYM miejscu z jawnych składników, unikać WARUNKÓW rozsianych po plikach, a "
                 "wartości zależne od konfiguracji definiować razem, obok siebie. Dodatkowo "
                 "warto wypisać wynikową ścieżkę w dzienniku, bo POWIELONA definicja w dwóch "
                 "plikach to niemal gwarantowany ROZJAZD przy następnej zmianie."
             ),
             expect="Warunek pokrywa jedną konfigurację albo właściwość jest pusta; liczyć ścieżki w jednym miejscu.")
]


def fill() -> None:
    register(_T)
