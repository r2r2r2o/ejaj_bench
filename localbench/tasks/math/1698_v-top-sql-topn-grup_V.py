"""v-top-sql-topn-grup — SQL: top-2 wynagrodzenia w każdym dziale

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-sql-topn-grup", sql_ordered=True, domain="postgres", difficulty=4,
             title="SQL: top-2 wynagrodzenia w każdym dziale",
             prompt=(
                 "W tabeli `prac(id, dzial, pensja)` wypisz dla KAŻDEGO działu dwa najwyższe "
                 "wynagrodzenia (kolumny: dzial, pensja), sortując po dziale i pensji malejąco. "
                 "Użyj funkcji okienkowej. Odpowiedz w bloku ```sql```."
             ),
             max_tokens=600,
             kind="sql",
             sql_setup=(
                 "CREATE TABLE prac(id INT, dzial TEXT, pensja INT);"
                 "INSERT INTO prac VALUES (1,'IT',9000),(2,'IT',8000),(3,'IT',7000),"
                 "(4,'HR',5000),(5,'HR',4000);"
             ),
             sql_expected=[("HR", 5000.0), ("HR", 4000.0), ("IT", 9000.0), ("IT", 8000.0)],
             tags=["sql"],
             expect="IT 9000, IT 8000, HR 5000, HR 4000. Klucz: ROW_NUMBER() OVER "
                    "(PARTITION BY dzial ORDER BY pensja DESC) i filtr <= 2. "
                    "Bez PARTITION dostaniemy globalny top-2 (9000, 8000), co jest błędem.",
             solution="SELECT dzial, pensja FROM (\n"
                      "  SELECT dzial, pensja,\n"
                      "         ROW_NUMBER() OVER (PARTITION BY dzial ORDER BY pensja DESC) AS rn\n"
                      "  FROM prac) t\n"
                      "WHERE rn <= 2\n"
                      "ORDER BY dzial, pensja DESC")
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
