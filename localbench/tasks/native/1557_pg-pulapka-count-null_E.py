"""pg-pulapka-count-null — PostgreSQL: count(*) vs count(kolumna)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

SKLEP_SETUP = """
CREATE TABLE klienci (
    id      int PRIMARY KEY,
    imie    text NOT NULL,
    miasto  text
);
CREATE TABLE zamowienia (
    id         int PRIMARY KEY,
    klient_id  int REFERENCES klienci(id),
    kwota      numeric(10,2) NOT NULL,
    data       date NOT NULL
);
INSERT INTO klienci VALUES (1,'Ala','Warszawa'), (2,'Bob','Kraków'), (3,'Cyril',NULL);
INSERT INTO zamowienia VALUES
    (10, 1, 100.00, '2026-01-05'),
    (11, 1, 250.00, '2026-02-10'),
    (12, 2,  50.00, '2026-02-11'),
    (13, 2, 400.00, '2026-03-01');
"""

_T: list[Task] = [
    Task(key="pg-pulapka-count-null", domain="postgres", kind="postgres", difficulty=2,
             tags=["edge"],
             title="PostgreSQL: count(*) vs count(kolumna)",
             prompt=("W tabeli `klienci(id, imie, miasto)` jeden wiersz ma `miasto = NULL`. "
                     "Wypisz jedną linię z dwiema kolumnami: `wszyscy` = liczba wszystkich klientów "
                     "oraz `z_miastem` = liczba klientów mających niepuste miasto."),
             max_tokens=300,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(3, 2)],
             expect="SELECT count(*) AS wszyscy, count(miasto) AS z_miastem FROM klienci;",
             solution="SELECT count(*) AS wszyscy, count(miasto) AS z_miastem FROM klienci")
]


def fill() -> None:
    register(_T)
