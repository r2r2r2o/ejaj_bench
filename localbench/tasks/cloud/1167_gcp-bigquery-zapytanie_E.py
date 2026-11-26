"""gcp-bigquery-zapytanie — GCP: zapytanie w BigQuery

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="gcp-bigquery-zapytanie", domain="gcp", difficulty=2, tags=STATIC,
             title="GCP: zapytanie w BigQuery",
             prompt=("Napisz zapytanie BigQuery, które policzy liczbę wierszy w tabeli "
                     "`projekt.dataset.tabela` i pogrupuje po kolumnie `kraj`. Wspomnij o "
                     "rozliczaniu za skanowane dane."),
             max_tokens=350,
             evaluator=must_have([["select"], ["count"], ["group by"], ["scan", "skanowan", "bytes"]]),
             expect="`SELECT kraj, COUNT(*) AS n FROM projekt.dataset.tabela GROUP BY kraj`. "
                    "BigQuery liczy za bajty skanowane — pomaga partycjonowanie, klastrowanie i "
                    "wybieranie tylko potrzebnych kolumn (unikaj `SELECT *`).")
]


def fill() -> None:
    register(_T)
