"""olap-gwiazda-vs-platek — OLAP: schemat gwiazdy vs płatka śniegu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="olap-gwiazda-vs-platek", domain="olap", difficulty=2, tags=STATIC,
             title="OLAP: schemat gwiazdy vs płatka śniegu",
             prompt=("Czym różni się schemat gwiazdy od płatka śniegu w modelowaniu hurtowni "
                     "danych? Który wybrać i dlaczego?"),
             max_tokens=900,
             evaluator=must_have([["gwiazd", "star"], ["platek", "snowflake", "snieg"],
                                  ["denormaliz", "normaliz", "wymiar", "dimension"]]),
             expect="Gwiazda: jedna tabela faktów + zdenormalizowane wymiary (jeden poziom), mniej "
                    "joinów, szybsze zapytania — domyślny wybór. Płatek śniegu: wymiary "
                    "znormalizowane w hierarchie, mniej redundancji, ale więcej joinów "
                    "i wolniejsze zapytania.")
]


def fill() -> None:
    register(_T)
