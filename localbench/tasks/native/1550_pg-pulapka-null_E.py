"""pg-pulapka-null — PostgreSQL: pułapka NULL w porównaniu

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
    Task(key="pg-pulapka-null", domain="postgres", kind="postgres", difficulty=2,
             tags=["edge"],
             title="PostgreSQL: pułapka NULL w porównaniu",
             prompt=("W tabeli `klienci(id, imie, miasto)` jeden klient ma `miasto = NULL`. "
                     "Ile wierszy zwróci `SELECT count(*) FROM klienci WHERE miasto <> 'Warszawa'`? "
                     "Zwróć zapytanie SELECT, które poda poprawną liczbę klientów **nie** z Warszawy, "
                     "łącznie z tymi bez miasta. Wynik ma być jedną liczbą."),
             max_tokens=350,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(2,)],
             expect="2 — bo `NULL <> 'Warszawa'` daje NULL (nie TRUE). Trzeba "
                    "`WHERE miasto <> 'Warszawa' OR miasto IS NULL` albo `WHERE miasto IS DISTINCT FROM 'Warszawa'`.",
             solution="SELECT count(*) FROM klienci WHERE miasto IS DISTINCT FROM 'Warszawa'")
]


def fill() -> None:
    register(_T)
