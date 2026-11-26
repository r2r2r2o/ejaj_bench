"""yaml-u-bezpieczne-wczytywanie — YAML: uruchomienie kodu przy wczytaniu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-u-bezpieczne-wczytywanie", domain="yaml", difficulty=5, tags=["statyczna"],
             title="YAML: uruchomienie kodu przy wczytaniu (ultra hard)",
             prompt=(
                 "Aplikacja wczytuje YAML od użytkownika. Ktoś przysłał plik, po którym serwer "
                 "wykonał polecenie systemowe. Wyjaśnij mechanizm i zabezpiecz wczytywanie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["safe_load", "bezpieczn", "safe"],
                 ["python/object", "!!python", "konstruktor", "obiekt", "object"],
                 ["wykonan", "wykonania", "uruchomien", "kod", "polecenie"],
                 ["full_load", "unsafe_load", "load(", "nie używaj load", "nie uzywaj load"],
                 ["walidacj", "schemat", "schema", "jsonschema", "whitelist", "dozwolon"],
                 ["rozmiar", "limit", "bomb", "bombardowanie", "rekurencj", "zasob"],
             ]),
             solution=("Niebezpieczny `yaml.load(data, Loader=yaml.UnsafeLoader)` lub "
                       "`yaml.unsafe_load` może konstruować obiekty z tagów !!python/object "
                       "i wykonać kod. We współczesnym PyYAML 6 wywołanie yaml.load bez "
                       "argumentu Loader kończy się TypeError, a nie wykonaniem obiektu. "
                       "Dla niezaufanych danych używaj safe_load, walidacji względem schematu "
                       "i limitów rozmiaru, głębokości oraz zasobów; safe_load nie zastępuje "
                       "kontroli zasobów ani walidacji danych."),
             expect="UnsafeLoader/unsafe_load może konstruować obiekty i wykonać kod; PyYAML 6 wymaga Loader. safe_load, schemat i limit zasobów.")
]


def fill() -> None:
    register(_T)
