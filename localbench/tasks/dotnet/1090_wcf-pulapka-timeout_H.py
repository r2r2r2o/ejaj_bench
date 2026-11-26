"""wcf-pulapka-timeout — Pułapka WCF: domyślne timeouty

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wcf-pulapka-timeout", domain="wcf", difficulty=3, tags=STATIC + ["edge"],
             title="Pułapka WCF: domyślne timeouty",
             prompt=("Klient WCF rzuca `TimeoutException` po ~1 minucie mimo sprawnego serwera. "
                     "Co jest przyczyną i jak zwiększyć limit?"),
             max_tokens=700,
             evaluator=must_have([["timeout"], ["sendtimeout", "receivetimeout",
                                               "openclose", "open", "close", "binding"]]),
             # F0539: po stronie klienta liczy się OperationTimeout/SendTimeout
             # (budżet na odpowiedź); minuta to domyślna bindu, nie diagnoza warstwy.
             expect="Po stronie klienta operację limituje OperationTimeout dziedziczony z SendTimeout "
                    "bindingu (budżet na odpowiedź; ReceiveTimeout klienta jest nieużywany); domyślne "
                    "timeouty w bindingu (1 minuta) są za krótkie. Zwiększ je w konfiguracji bindingu "
                    "albo w kodzie `binding.SendTimeout = TimeSpan.FromMinutes(5)` — ale to zmiana "
                    "budżetu, nie diagnoza wolnej warstwy.")
]


def fill() -> None:
    register(_T)
