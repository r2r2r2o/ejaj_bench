"""sqlite-h-klucz-obcy-wylaczony — SQLite: znaleźć sieroty po niewymuszonym kluczu obcym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-h-klucz-obcy-wylaczony", domain="sqlite", kind="sql", difficulty=3,
             tags=["edge"],
             title="SQLite: znaleźć sieroty po niewymuszonym kluczu obcym",
             prompt=(
                 "Powiazania sa zadeklarowane, ale egzekwowanie wylaczone, wiec w bazie zostaly "
                 "wiersze wskazujace na nieistniejacego rodzica. Wypisz `id` wierszy z tabeli "
                 "`dziecko`, ktore maja ustawione `rodzic_id`, ale nie ma takiego `id` w tabeli "
                 "`rodzic`. Posortuj rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=600,
             sql_setup="""
CREATE TABLE rodzic (id INTEGER PRIMARY KEY, nazwa TEXT);
CREATE TABLE dziecko (id INTEGER PRIMARY KEY, rodzic_id INTEGER REFERENCES rodzic(id), nazwa TEXT);
INSERT INTO rodzic VALUES (1,'A'),(2,'B');
INSERT INTO dziecko VALUES (1,1,'x'),(2,2,'y'),(3,99,'sierota'),(4,NULL,'bez rodzica');
""",
             sql_expected=[(3,)],
             expect="SELECT d.id FROM dziecko d WHERE d.rodzic_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM rodzic r WHERE r.id = d.rodzic_id) ORDER BY d.id;",
             solution="SELECT d.id FROM dziecko d WHERE d.rodzic_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM rodzic r WHERE r.id = d.rodzic_id) ORDER BY d.id")
]


def fill() -> None:
    register(_T)
