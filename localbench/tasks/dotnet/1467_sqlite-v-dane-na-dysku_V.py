"""sqlite-v-dane-na-dysku — SQLite: różnice między dwiema wersjami tabeli

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-v-dane-na-dysku", sql_ordered=True, domain="sqlite", kind="sql", difficulty=4,
             title="SQLite: różnice między dwiema wersjami tabeli",
             prompt=(
                 "Przed migracja dane skopiowano do tabeli `osoby_nowe`; teraz trzeba sprawdzic, "
                 "co sie nie zgadza. Wypisz `id` i `imie` wierszy, ktore sa w `osoby_stare`, a "
                 "brak ich w `osoby_nowe` (porownuj obie kolumny naraz), albo ktore wystepuja w "
                 "obu tabelach, ale z innym `imie`. Posortuj rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE osoby_stare (id INTEGER PRIMARY KEY, imie TEXT);
CREATE TABLE osoby_nowe (id INTEGER PRIMARY KEY, imie TEXT);
INSERT INTO osoby_stare VALUES (1,'Ala'),(2,'Bob'),(3,'Cyril'),(4,'Dana');
INSERT INTO osoby_nowe VALUES (1,'Ala'),(2,'Robert'),(4,'Dana');
""",
             sql_expected=[(2, "Bob"), (3, "Cyril")],
             expect="SELECT id, imie FROM osoby_stare EXCEPT SELECT id, imie FROM osoby_nowe ORDER BY id;",
             solution="SELECT id, imie FROM osoby_stare EXCEPT SELECT id, imie FROM osoby_nowe ORDER BY id")
]


def fill() -> None:
    register(_T)
