"""orm-h-stan-encji — ORM: zmiana pola raz trafia do bazy, raz nie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-h-stan-encji", domain="orm", difficulty=3,
             tags=["edge", "statyczna"],
             title="ORM: zmiana pola raz trafia do bazy, raz nie",
             prompt=(
                 "Zmiana właściwości encji pobranej z kontekstu zapisuje się sama, a w innym "
                 "miejscu ta sama zmiana ginie. Wyjaśnij, od czego zależy zapis."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["śledzi", "sledzi", "obserwuje", "śledzen", "sledzen", "zmienion", "brud"],
                 ["sesj", "scope", "jednost", "unit of work", "obszar", "trwałości"],
                 ["wysyła", "wysyla", "automatyczn", "na końcu", "przy zatwierdzeniu", "flush"],
                 ["odłączon", "odlaczon", "poza kontekst", "kopia", "nowa instancja", "stan"],
             ]),
             solution=(
                 "Encje w KONTEKŚCIE (JEDNOSTCE PRACY) są ŚLEDZONE: warstwa zapamiętuje stan pól i przy ZAPISIE "
                 "(automatycznym, przed zatwierdzeniem transakcji) wysyła aktualizacje dla "
                 "obiektów ZMIENIONYCH. Jeśli obiekt jest ZARZĄDZANY, zmiana trafia sama. W "
                 "drugim przypadku obiekt był POZA kontekstem: powstał z innego zapytania, jest "
                 "KOPIĄ albo nową INSTANCJĄ tego samego wiersza — nikt go nie ŚLEDZI, więc "
                 "zmiana GINIE. Rozwiązanie: wiedzieć, w jakim STANIE jest obiekt i pracować w "
                 "granicach kontekstu, a obiekty odłączone jawnie dołączać. Markowanie „całej "
                 "encjij jako zmienionej” działa, ale nadpisuje wszystkie kolumny — ryzykowne "
                 "przy równoczesnej edycji."
             ),
             expect="Śledzenie w kontekście i zapis przy zatwierdzeniu; obiekt odłączony nie jest śledzony i zmiana ginie.")
]


def fill() -> None:
    register(_T)
