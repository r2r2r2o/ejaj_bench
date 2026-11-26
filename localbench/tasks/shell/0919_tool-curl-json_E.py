"""tool-curl-json — Narzędzia: curl — POST z JSON

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-curl-json", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: curl — POST z JSON",
         prompt=("Napisz polecenie `curl`, które wyśle POST z JSON-em `{\"name\": \"Ala\"}` na "
                 "`https://api.example.com/users`. Format: `curl ...`."),
         max_tokens=350,
         evaluator=kw([("POST", ["-x post", "--request post", "-xpost"]),
                       ("json", ["content-type: application/json", "content-type:application/json"]),
                       ("dane", ["-d ", "--data", "--json"])]),
         expect="curl -X POST -H 'Content-Type: application/json' -d '{\"name\": \"Ala\"}' "
                "https://api.example.com/users")
]


def fill() -> None:
    register(_T)
