"""dane-sql-join — SQL: JOIN i agregacja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="dane-sql-join", sql_ordered=True, domain="dane", difficulty=2, lang="pl",
        title="SQL: JOIN i agregacja",
        prompt=(
            "Baza SQLite ma tabele:\n"
            "`klienci(id, imie, miasto)` oraz `zamowienia(id, klient_id, kwota, data)`.\n"
            "Napisz JEDNO zapytanie zwracające `imie` i `suma` (suma kwot zamówień) dla klientów, "
            "którzy mają co najmniej 2 zamówienia. Posortuj malejąco po `suma`.\n"
            "Zwróć tylko SQL w bloku ```sql."
        ),
        max_tokens=500, kind="sql",
        sql_setup="""
CREATE TABLE klienci (id INTEGER PRIMARY KEY, imie TEXT, miasto TEXT);
CREATE TABLE zamowienia (id INTEGER PRIMARY KEY, klient_id INTEGER, kwota REAL, data TEXT);
INSERT INTO klienci VALUES (1,'Ala','Warszawa'),(2,'Bob','Kraków'),(3,'Cyd','Gdańsk');
INSERT INTO zamowienia VALUES
 (1,1,100,'2024-01-01'),(2,1,250,'2024-02-01'),(3,2,50,'2024-01-05'),
 (4,1,30,'2024-03-01'),(5,2,70,'2024-04-01'),(6,3,500,'2024-05-01');
""",
        sql_expected=[("Ala", 380.0), ("Bob", 120.0)],
        solution="SELECT k.imie, SUM(z.kwota) AS suma\nFROM klienci k JOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.id, k.imie HAVING COUNT(*) >= 2\nORDER BY suma DESC;",
        expect="Ala 380, Bob 120",
    )
]


def fill() -> None:
    register(_T)
