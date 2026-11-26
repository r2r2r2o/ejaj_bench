"""azure-pulapka-klucz-w-kodzie — Pułapka Azure: klucz w kodzie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="azure-pulapka-klucz-w-kodzie", domain="azure", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka Azure: klucz w kodzie",
             prompt=("W kodzie aplikacji jest `AccountKey=...` na sztywno. Dlaczego to złe i jak "
                     "to naprawić w Azure? Wskaż konkretną usługę."),
             max_tokens=700,
             evaluator=must_have([["key vault", "keyvault", "key-vault", "managed identity",
                                   "tozsamosci zarzadzanej"],
                                  ["kod", "repozytorium", "repo", "hardkod", "na sztywno"]]),
             expect="Sekret w kodzie trafia do repozytorium i historii gita. Naprawa: Azure Key "
                    "Vault + Managed Identity (aplikacja pobiera sekret bez hasła), ewentualnie "
                    "konfiguracja aplikacji z referencją do Key Vault.")
]


def fill() -> None:
    register(_T)
