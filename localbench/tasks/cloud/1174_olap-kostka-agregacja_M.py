"""olap-kostka-agregacja — OLAP: agregacje i roll-up

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="olap-kostka-agregacja", domain="olap", difficulty=3, tags=STATIC,
             title="OLAP: agregacje i roll-up",
             prompt=("Co to jest operacja roll-up i drill-down w OLAP? Podaj przykład zapytania SQL "
                     "z `GROUP BY ROLLUP`."),
             max_tokens=500,
             evaluator=must_have([["roll-up", "rollup", "roll up"],
                                  ["drill-down", "drilldown", "drill down"],
                                  ["group by", "rollup"]]),
             expect="Roll-up: agregacja w górę hierarchii (miesiąc → kwartał → rok). Drill-down: "
                    "w dół (rok → miesiąc → dzień). SQL: SELECT rok, miesiac, SUM(kwota) "
                    "FROM sprzedaz GROUP BY ROLLUP (rok, miesiac).")
]


def fill() -> None:
    register(_T)
