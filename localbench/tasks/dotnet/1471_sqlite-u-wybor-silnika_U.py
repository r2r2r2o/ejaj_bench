"""sqlite-u-wybor-silnika — SQLite: stan konta na wskazany moment

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-u-wybor-silnika", sql_ordered=True, sql_required_columns={1: "stan"}, domain="sqlite", kind="sql", difficulty=5,
             title="SQLite: stan konta na wskazany moment",
             prompt=(
                 "Tabela `operacje(id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER)` "
                 "zawiera historie wplat (kwoty dodatnie) i wyplat (ujemne). Wypisz `konto` i "
                 "stan konta (sume `kwota`) na moment `ts <= 40`, tylko dla operacji "
                 "uwzglednionych w tym zakresie, posortowane rosnaco po `konto`. Kolumne ze stanem "
                 "nazwij `stan`. Zwroc zapytanie SQL."
             ),
             max_tokens=800,
             sql_setup="""
CREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);
INSERT INTO operacje VALUES (1,'A',100,10),(2,'A',-30,20),(3,'B',50,15),(4,'A',20,40),(5,'B',-5,45),(6,'A',-60,50),(7,'B',10,60);
""",
             sql_expected=[("A", 90), ("B", 50)],
             expect="SELECT konto, SUM(kwota) AS stan FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto;",
             solution="SELECT konto, SUM(kwota) AS stan FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto")
]


def fill() -> None:
    register(_T)
