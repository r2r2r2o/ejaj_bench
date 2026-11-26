"""sqlite-indeksy — SQLite: filtr, sortowanie i LIMIT

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-indeksy", sql_ordered=True, domain="sqlite", kind="sql", difficulty=2,
             title="SQLite: filtr, sortowanie i LIMIT",
             prompt=("Tabela `logi(id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER)` zawiera wpisy "
                     "poziomów `INFO`, `WARN`, `ERROR`. Wypisz `id` trzech wpisów o **największym** "
                     "`czas` (bez względu na poziom), malejąco po `czas`. Zwróć zapytanie SQL."),
             max_tokens=300,
             sql_setup="""
CREATE TABLE logi (id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER);
INSERT INTO logi VALUES (1,'INFO',100), (2,'ERROR',300), (3,'ERROR',200), (4,'WARN',400), (5,'ERROR',500), (6,'INFO',600);
""",
             sql_expected=[(6,), (5,), (4,)],
             expect="SELECT id FROM logi ORDER BY czas DESC LIMIT 3;",
             solution="SELECT id FROM logi ORDER BY czas DESC LIMIT 3")
]


def fill() -> None:
    register(_T)
