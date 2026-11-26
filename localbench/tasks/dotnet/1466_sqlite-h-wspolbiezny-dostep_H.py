"""sqlite-h-wspolbiezny-dostep — SQLite: najnowszy wpis na użytkownika

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-h-wspolbiezny-dostep", sql_ordered=True, domain="sqlite", kind="sql", difficulty=3,
             tags=["edge"],
             title="SQLite: najnowszy wpis na użytkownika",
             prompt=(
                 "Tabela `dziennik(id INTEGER PRIMARY KEY, uzytkownik TEXT, ts INTEGER)` zawiera "
                 "wpisy wielu uzytkownikow. Dla kazdego uzytkownika wypisz jego nazwe i `id` "
                 "najnowszego wpisu (najwieksze `ts`); przy rownej wartosci `ts` wybierz wieksze "
                 "`id`. Posortuj rosnaco po nazwie uzytkownika. Zwroc zapytanie SQL."
             ),
             max_tokens=600,
             sql_setup="""
CREATE TABLE dziennik (id INTEGER PRIMARY KEY, uzytkownik TEXT, ts INTEGER);
INSERT INTO dziennik VALUES (1,'ala',100),(2,'bob',100),(3,'ala',300),(4,'bob',300),(5,'ala',200),(6,'cyryl',50),(7,'bob',300);
""",
             sql_expected=[("ala", 3), ("bob", 7), ("cyryl", 6)],
             expect="SELECT d.uzytkownik, d.id FROM dziennik d WHERE d.id = (SELECT d2.id FROM dziennik d2 WHERE d2.uzytkownik = d.uzytkownik ORDER BY d2.ts DESC, d2.id DESC LIMIT 1) ORDER BY d.uzytkownik;",
             solution="SELECT d.uzytkownik, d.id FROM dziennik d WHERE d.id = (SELECT d2.id FROM dziennik d2 WHERE d2.uzytkownik = d.uzytkownik ORDER BY d2.ts DESC, d2.id DESC LIMIT 1) ORDER BY d.uzytkownik")
]


def fill() -> None:
    register(_T)
