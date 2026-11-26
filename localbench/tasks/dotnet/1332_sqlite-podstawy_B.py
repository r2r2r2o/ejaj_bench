"""sqlite-podstawy — SQLite: SELECT i typy dynamiczne (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-podstawy", sql_ordered=True, domain="sqlite", kind="sql", difficulty=1,
             title="SQLite: SELECT i typy dynamiczne (banalne)",
             prompt=("W tabeli `pracownicy(id INTEGER, imie TEXT, pensja REAL)` wypisz `imie` i "
                     "`pensja` pracowników z pensją powyżej 4000, posortowanych malejąco po pensji. "
                     "Zwróć zapytanie SQL."),
             max_tokens=300,
             sql_setup="""
CREATE TABLE pracownicy (id INTEGER PRIMARY KEY, imie TEXT, pensja REAL);
INSERT INTO pracownicy VALUES (1,'Ala',5000), (2,'Bob',3500), (3,'Cyril',4200), (4,'Granica',4000);
""",
             sql_expected=[("Ala", 5000.0), ("Cyril", 4200.0)],
             expect="SELECT imie, pensja FROM pracownicy WHERE pensja > 4000 ORDER BY pensja DESC;",
             solution="SELECT imie, pensja FROM pracownicy WHERE pensja > 4000 ORDER BY pensja DESC")
]


def fill() -> None:
    register(_T)
