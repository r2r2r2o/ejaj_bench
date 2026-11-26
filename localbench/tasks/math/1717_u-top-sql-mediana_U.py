"""u-top-sql-mediana — SQL: mediana bez funkcji okienkowych (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="u-top-sql-mediana", sql_forbid_windows=True, domain="postgres", difficulty=5,
             title="SQL: mediana bez funkcji okienkowych (ekstremalne)",
             prompt=(
                 "W tabeli `pomiar(id INT, wartosc INT)` policz medianę kolumny `wartosc` "
                 "JEDNYM zapytaniem SELECT, bez funkcji okienkowych i bez `PERCENTILE_*`. "
                 "Zwróć jedną wartość. Odpowiedz w bloku ```sql```."
             ),
             max_tokens=800,
             kind="sql",
             sql_setup=(
                 "CREATE TABLE pomiar(id INT, wartosc INT);"
                 "INSERT INTO pomiar VALUES (1,10),(2,20),(3,30),(4,40),(5,100);"
             ),
             sql_expected=[(30.0,)],
             tags=["sql"],
             expect="30. Mediana to środkowa wartość; dla parzystej liczby wierszy średnia dwóch środkowych.",
             solution="SELECT AVG(wartosc) FROM (SELECT wartosc FROM pomiar ORDER BY wartosc "
                      "LIMIT 2 - (SELECT COUNT(*) FROM pomiar) % 2 "
                      "OFFSET ((SELECT COUNT(*) FROM pomiar) - 1) / 2)")
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
