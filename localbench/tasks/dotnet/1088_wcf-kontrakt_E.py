"""wcf-kontrakt — WCF: kontrakt serwisu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wcf-kontrakt", domain="wcf", difficulty=2, tags=STATIC,
             title="WCF: kontrakt serwisu",
             prompt=("Jak zdefiniować kontrakt WCF? Pokaż interfejs z `[ServiceContract]` i "
                     "`[OperationContract]` oraz wyjaśnij rolę obu atrybutów."),
             max_tokens=900,
             evaluator=must_have([["servicecontract"], ["operationcontract"],
                                  ["interface", "interfejs"]]),
             expect="`[ServiceContract]` na interfejsie opisuje serwis, `[OperationContract]` na "
                    "metodach oznacza operacje wystawione klientom: "
                    "`[ServiceContract] public interface IUsluga { [OperationContract] int Dodaj(int a, int b); }`.")
]


def fill() -> None:
    register(_T)
