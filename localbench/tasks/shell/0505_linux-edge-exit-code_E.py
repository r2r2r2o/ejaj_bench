"""linux-edge-exit-code — Edge case: kod wyjścia w potoku

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.shard07_review import pipefail

_T: list[Task] = [
    Task(key="linux-edge-exit-code", domain="linux", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: kod wyjścia w potoku",
         prompt=("`set -o pipefail` — co zmienia i dlaczego bez niego `cmd | tee log` może zwrócić 0 mimo błędu? "
                 "Podaj status, który zwraca potok domyślnie. Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=pipefail,
         expect="Domyślnie status potoku to status ostatniego polecenia (`tee`). "
                "Z pipefail potok zwraca status ostatniego od prawej polecenia, które zakończyło "
                "się niezerowo, a zero, gdy wszystkie się powiodły.")
]


def fill() -> None:
    register(_T)
