"""msbuild-h-kolejnosc-eval — MSBuild: właściwość ma inną wartość, niż wynika z pliku

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-h-kolejnosc-eval", domain="msbuild", difficulty=3,
             tags=["edge", "statyczna"],
             title="MSBuild: właściwość ma inną wartość, niż wynika z pliku",
             prompt=(
                 "W pliku projektu właściwość jest ustawiona na konkretną wartość, a podczas "
                 "budowania przyjmuje inną. Wyjaśnij, w jakiej kolejności czytane są definicje, "
                 "i jak sprawdzić, skąd pochodzi wartość."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["import", "importowan", "włączan", "wlaczan", "dołączan", "dolaczan", "kolejnośc", "kolejnosc"],
                 ["nadpisan", "nadpisuj", "późniejsz", "pozniejsz", "wygrywa", "ostatni"],
                 ["obraz", "diagnostyk", "dziennik", "log", "szczegółow", "szczegolow", "verbos"],
                 ["katalog", "wyżej", "wyzej", "nadrzędn", "nadrzedn", "dziedzicz", "wspóln", "wspoln"],
             ]),
             solution=(
                 "Plik jest czytany liniowo, a IMPORTY włączają kolejne pliki w miejscu "
                 "wystąpienia, więc definicja PÓŹNIEJSZA NADPISUJE wcześniejszą — także ta z "
                 "pliku wspólnego w katalogu WYŻEJ, jeśli jest importowany po tobie. Dlatego "
                 "wartość „z pliku” bywa przesłonięta. Jak sprawdzić: uruchomić budowanie z "
                 "pełnym DZIENNIKIEM diagnostycznym — pokazuje, gdzie i jaka wartość została "
                 "przypisana; dodatkowo wypisać wartość w celu diagnostycznym. Praktyka: "
                 "ustawienia globalne w plikach dziedziczonych z KATALOGU NADRZĘDNEGO, a lokalne "
                 "tylko nadpisania z komentarzem, dlaczego."
             ),
             expect="Importy włączane w miejscu, późniejsze nadpisują; dziennik diagnostyczny i pliki z katalogu wyżej.")
]


def fill() -> None:
    register(_T)
