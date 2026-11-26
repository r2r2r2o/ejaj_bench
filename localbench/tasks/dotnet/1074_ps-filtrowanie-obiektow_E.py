"""ps-filtrowanie-obiektow — PowerShell: Where-Object

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-filtrowanie-obiektow", domain="powershell", difficulty=2, tags=STATIC,
             title="PowerShell: Where-Object",
             prompt=("Napisz polecenie PowerShell, które znajdzie procesy zużywające więcej niż 100 MB "
                     "pamięci i wypisze ich nazwę oraz wartość WorkingSet. Wyjaśnij, dlaczego "
                     "PowerShell porównuje obiekty, a nie tekst."),
             max_tokens=500,
             evaluator=must_have([["where-object", "?"], ["workingset"],
                                  ["obiekt", "object"]]),
             expect="`Get-Process | Where-Object { $_.WorkingSet -gt 100MB } | "
                    "Select-Object Name, WorkingSet`. PowerShell operuje na obiektach .NET, więc "
                    "`$_.WorkingSet` to liczba, a nie tekst do parsowania.")
]


def fill() -> None:
    register(_T)
