"""sqlite-v-wersja-bazy — SQLite: wykryć duplikaty w zaimportowanych danych

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-v-wersja-bazy", sql_ordered=True, domain="sqlite", kind="sql", difficulty=4,
             title="SQLite: wykryć duplikaty w zaimportowanych danych",
             prompt=(
                 "Po imporcie w tabeli `import_wiersze(id, email, ts)` sa powtorzone adresy. "
                 "Wypisz `email` wystepujace wiecej niz raz oraz liczbe jego wystapien, "
                 "posortowane malejaco po liczbie wystapien, a przy rownych liczbach rosnaco po "
                 "`email`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE import_wiersze (id INTEGER PRIMARY KEY, email TEXT, ts INTEGER);
INSERT INTO import_wiersze VALUES (1,'a@x.pl',10),(2,'b@x.pl',10),(3,'a@x.pl',20),(4,'c@x.pl',30),(5,'b@x.pl',20),(6,'a@x.pl',30);
""",
             sql_expected=[("a@x.pl", 3), ("b@x.pl", 2)],
             expect="SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY COUNT(*) DESC, email;",
             solution="SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY COUNT(*) DESC, email")
]


def fill() -> None:
    register(_T)
