"""sqlite-h-typ-kolumny — SQLite: wybrać tylko wiersze z poprawnym typem wartości

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-h-typ-kolumny", sql_ordered=True, domain="sqlite", kind="sql", difficulty=3,
             tags=["edge"],
             title="SQLite: wybrać tylko wiersze z poprawnym typem wartości",
             prompt=(
                 "Kolumna `wartosc` w tabeli `pomiary` ma mieszane typy: czesc wierszy to liczby "
                 "(przechowywane jako integer albo real), czesc to tekst, jest tez wartosc pusta. "
                 "Wypisz `id` i `wartosc` wierszy, w ktorych `wartosc` jest przechowywana jako "
                 "liczba (integer albo real), posortowane rosnaco po `wartosc`, a przy rownych "
                 "wartosciach rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=600,
             sql_setup="""
CREATE TABLE pomiary (id INTEGER PRIMARY KEY, wartosc NUMERIC);
INSERT INTO pomiary VALUES (1,'10'),(2,10),(3,'12.5'),(4,'brak'),(5,NULL),(6,'3'),(7,'1e3'),(8,0),(9,-7);
""",
             sql_expected=[(9, -7), (8, 0), (6, 3.0), (1, 10.0), (2, 10.0), (3, 12.5), (7, 1000.0)],
             expect="SELECT id, wartosc FROM pomiary WHERE typeof(wartosc) IN ('integer','real') ORDER BY wartosc, id;",
             solution="SELECT id, wartosc FROM pomiary WHERE typeof(wartosc) IN ('integer','real') ORDER BY wartosc, id")
]


def fill() -> None:
    register(_T)
