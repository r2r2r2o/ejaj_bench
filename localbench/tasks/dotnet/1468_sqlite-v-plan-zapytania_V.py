"""sqlite-v-plan-zapytania — SQLite: znaleźć konta niezgodne z zapisem operacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-v-plan-zapytania", sql_ordered=True, domain="sqlite", kind="sql", difficulty=4,
             title="SQLite: znaleźć konta niezgodne z zapisem operacji",
             prompt=(
                 "Tabela `konta(id, saldo)` powinna zgadzac sie z suma `kwota` z tabeli "
                 "`operacje(id_konta, kwota)`. Wypisz `id` kont, dla ktorych zapisane `saldo` "
                 "roznis sie od sumy operacji (konto bez operacji ma sume zero). Posortuj rosnaco "
                 "po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE konta (id INTEGER PRIMARY KEY, saldo NUMERIC);
CREATE TABLE operacje (id INTEGER PRIMARY KEY, id_konta INTEGER, kwota NUMERIC);
INSERT INTO konta VALUES (1,150),(2,0),(3,40),(4,-5);
INSERT INTO operacje VALUES (1,1,100),(2,1,50),(3,2,-10),(4,2,10),(5,3,50);
""",
             sql_expected=[(3,), (4,)],
             expect="SELECT k.id FROM konta k LEFT JOIN operacje o ON o.id_konta = k.id GROUP BY k.id, k.saldo HAVING k.saldo <> COALESCE(SUM(o.kwota), 0) ORDER BY k.id;",
             solution="SELECT k.id FROM konta k LEFT JOIN operacje o ON o.id_konta = k.id GROUP BY k.id, k.saldo HAVING k.saldo <> COALESCE(SUM(o.kwota), 0) ORDER BY k.id")
]


def fill() -> None:
    register(_T)
