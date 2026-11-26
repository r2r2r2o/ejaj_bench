"""mvvm-h-powiadomienie-brak — MVVM: pole zmienia wartość, a widok się nie odświeża

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-h-powiadomienie-brak", domain="mvvm", difficulty=3,
             tags=["edge", "statyczna"],
             title="MVVM: pole zmienia wartość, a widok się nie odświeża",
             prompt=(
                 "Przycisk zmienia właściwość w modelu widoku, ale interfejs pokazuje starą "
                 "wartość. Wyjaśnij, jak działa powiadamianie o zmianie i czego brakuje."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["powiadomien", "notyfikacj", "zdarzen", "event", "propertychanged", "sygnał", "sygnal"],
                 ["nazw", "nazwa właściwoś", "nazwa wlasciwos", "identyfikator", "klucz", "string"],
                 ["setter", "ustawiani", "przypisan", "przypisanie", "wywołaj", "wywolaj", "podniesienie"],
                 ["wiązani", "wiazani", "binding", "dwukierunk", "tryb", "odbiorca", "nasłuchuje", "nasluchuje"],
             ]),
             solution=(
                 "Widok nie czyta wartości w kółko — nasłuchuje POWIADOMIENIA o zmianie "
                 "(zdarzenia właściwości), a w nim dostaje NAZWĘ właściwości, której dotyczy. Brak "
                 "odświeżenia oznacza, że powiadomienie nie zostało PODNIESIONE albo podano w nim "
                 "inną NAZWĘ niż ta, do której przywiązany jest widok. Typowe przyczyny: SETTER "
                 "przypisuje pole bez wywołania powiadomienia; powiadomienie jest w innym miejscu "
                 "niż zmiana; nazwa pochodzi z literału i rozjechała się przy zmianie nazwy "
                 "właściwości. Wiązanie dwukierunkowe działa tylko wtedy, gdy oba końce "
                 "uczestniczą — model widoku musi być OBSERWOWANY, a kolekcja dodatkowo "
                 "powiadamiać o zmianach zawartości."
             ),
             expect="Powiadomienie z nazwą właściwości; brak podniesienia albo niezgodna nazwa psuje odświeżenie.")
]


def fill() -> None:
    register(_T)
