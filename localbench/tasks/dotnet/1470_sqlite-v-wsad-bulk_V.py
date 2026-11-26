"""sqlite-v-wsad-bulk — SQLite: najnowszy wpis w każdym poziomie logu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-v-wsad-bulk", sql_ordered=True, domain="sqlite", kind="sql", difficulty=4,
             title="SQLite: najnowszy wpis w każdym poziomie logu",
             prompt=(
                 "Tabela `logi(id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER)` miesza wpisy "
                 "poziomow `INFO`, `WARN` i `ERROR`. Dla kazdego poziomu wypisz `poziom`, `id` i "
                 "`czas` wpisu o najwiekszym `czas`; przy rownym `czas` wybierz wieksze `id`. "
                 "Posortuj rosnaco po `poziom`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE logi (id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER);
INSERT INTO logi VALUES (1,'INFO',100),(2,'ERROR',300),(3,'ERROR',200),(4,'WARN',400),(5,'ERROR',500),(6,'INFO',450),(7,'WARN',150),(8,'ERROR',500);
""",
             sql_expected=[("ERROR", 8, 500), ("INFO", 6, 450), ("WARN", 4, 400)],
             expect="SELECT poziom, id, czas FROM logi l WHERE id = (SELECT l2.id FROM logi l2 WHERE l2.poziom = l.poziom ORDER BY l2.czas DESC, l2.id DESC LIMIT 1) ORDER BY poziom;",
             solution="SELECT poziom, id, czas FROM logi l WHERE id = (SELECT l2.id FROM logi l2 WHERE l2.poziom = l.poziom ORDER BY l2.czas DESC, l2.id DESC LIMIT 1) ORDER BY poziom")
]


def fill() -> None:
    register(_T)
