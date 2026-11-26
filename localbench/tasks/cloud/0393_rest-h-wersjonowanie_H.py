"""rest-h-wersjonowanie — REST: wersjonowanie niezgodne wstecz

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-h-wersjonowanie", domain="rest", difficulty=3, tags=["edge", "statyczna"],
             title="REST: wersjonowanie niezgodne wstecz",
             prompt=(
                 "Interfejs ma zmienić kształt odpowiedzi w sposób niezgodny wstecz. Porównaj "
                 "sposoby oznaczania wersji i wskaż, co trzeba zaplanować poza samym numerem."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["ścieżk", "/v1", "path"],
                 ["nagłówk", "accept-version", "content-type"],
                 ["zgodn wstecz", "backward", "deprecat", "wycof"],
                 ["migracj", "okres przejściowy", "dokumentacj", "klient"],
             ]),
             solution=(
                 "Trzy szkoły: wersja w ŚCIEŻCE (`/v1/zamowienia`), w NAGŁÓWKU (`Accept-Version` "
                 "albo własny nagłówek) oraz w typie nośnika (`Content-Type`). Ścieżka jest "
                 "najprostsza w routingu i cache'owaniu, nagłówek nie zaśmieca adresów, a typ "
                 "nośnika bywa najczystszy semantycznie i najtrudniejszy w obsłudze. Sam numer nie "
                 "wystarczy: trzeba zaplanować zgodność wstecz (stare wersje żyją dalej), DEPRECATION "
                 "z datą wycofania, dokumentację migracji i okres PRZEJŚCIOWY, w którym obie "
                 "wersje działają — inaczej klienci padają z dnia na dzień."
             ),
             expect="Ścieżka/nagłówek/media type; deprecacja, migracja, okres przejściowy.")
]


def fill() -> None:
    register(_T)
