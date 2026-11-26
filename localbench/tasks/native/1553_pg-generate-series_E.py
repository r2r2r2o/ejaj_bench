"""pg-generate-series — PostgreSQL: generate_series i filtr

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="pg-generate-series", domain="postgres", kind="postgres", difficulty=2,
             title="PostgreSQL: generate_series i filtr",
             prompt=("Wypisz liczby parzyste z zakresu 1–10 włącznie, każdą w osobnym wierszu, "
                     "w kolumnie `n`, rosnąco. Skorzystaj z `generate_series`. Wynik to 5 wierszy."),
             max_tokens=300,
             sql_setup="",
             pg_require_series=True,
             sql_required_columns={0: "n"},
             sql_expected=[(2,), (4,), (6,), (8,), (10,)],
             expect="SELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n;",
             solution="SELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n")
]


def fill() -> None:
    register(_T)
