"""pg-typ-jsonb — PostgreSQL: jsonb i operator ->>

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="pg-typ-jsonb", domain="postgres", kind="postgres", difficulty=3,
             title="PostgreSQL: jsonb i operator ->>",
             prompt=("Tabela `zdarzenia(id int, dane jsonb)` z wierszem "
                     "`(1, '{\"typ\":\"login\",\"czas\":12}')`. Wypisz `typ` z JSON-a jako tekst "
                     "w kolumnie `typ` oraz `czas` jako liczbę całkowitą w kolumnie `czas`. "
                     "Jedna linia wyniku."),
             max_tokens=350,
             sql_setup="""
CREATE TABLE zdarzenia (id int, dane jsonb);
INSERT INTO zdarzenia VALUES (1, '{"typ":"login","czas":12}');
""",
             sql_expected=[("login", 12)],
             sql_required_columns={0: "typ", 1: "czas"},
             pg_required_types={0: (25, 1043), 1: (20, 21, 23)},
             expect="SELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia;",
             solution="SELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia")
]


def fill() -> None:
    register(_T)
