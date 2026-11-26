"""olap-h-grupowanie-sets — OLAP: GROUPING SETS (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-h-grupowanie-sets", domain="olap", difficulty=3, tags=["edge", "statyczna"],
             title="OLAP: GROUPING SETS (hard)",
             prompt=(
                 "Potrzebujesz jednego zapytania, które zwróci sprzedaż: (1) wg kraju "
                 "i roku, (2) tylko wg kraju, (3) tylko wg roku, (4) łącznie. "
                 "Podaj konstrukcję SQL, która to robi w JEDNYM przebiegu, i wyjaśnij, "
                 "czym różni się od UNION ALL."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["grouping sets", "grouping sets"],
                 ["union all", "union"],
                 ["jeden przebieg", "jedno przejście", "raz", "skan"],
                 ["rollup", "cube", "zbiór grup", "zbiory grup"],
             ]),
             solution=(
                 'Użyj `GROUP BY GROUPING SETS ((kraj, rok), (kraj), (rok), ())`. '
                 'W przeciwieństwie do `UNION ALL` czterech zapytań to jedno przejście '
                 'po danych (jeden skan), a nie cztery. `ROLLUP (kraj, rok)` dałby '
                 'hierarchię (kraj,rok) → (kraj) → (), ale nie da poziomu „tylko rok”, '
                 'dlatego tu potrzebne są jawne GROUPING SETS.'
             ),
             expect="GROUPING SETS z czterema zbiorami; jedno przejście vs cztery w UNION ALL.")
]


def fill() -> None:
    register(_T)
