"""dane-sql-grupowanie — SQL: GROUP BY z filtrem HAVING

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="dane-sql-grupowanie", domain="dane", difficulty=2, lang="pl",
        title="SQL: GROUP BY z filtrem HAVING",
        prompt=(
            "Tabele: `klienci(id, imie, miasto)` i `zamowienia(id, klient_id, kwota, data)`.\n"
            "Napisz zapytanie zwracające `miasto` i `liczba_zamowien` (liczba zamówień w mieście) "
            "tylko dla miast z więcej niż 2 zamówieniami. Posortuj po `liczba_zamowien` malejąco.\n"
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
        sql_expected=[("Warszawa", 3)],
        solution="SELECT k.miasto, COUNT(*) AS liczba_zamowien\nFROM klienci k JOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.miasto HAVING COUNT(*) > 2\nORDER BY liczba_zamowien DESC;",
        expect="Warszawa 3",
    )
]


def fill() -> None:
    register(_T)
