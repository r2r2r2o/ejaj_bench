"""ps-parametry-obowiazkowe — PowerShell: parametry funkcji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-parametry-obowiazkowe", domain="powershell", difficulty=2, tags=STATIC,
             title="PowerShell: parametry funkcji",
             prompt=("Napisz funkcję PowerShell `Pobierz-Plik` z obowiązkowym parametrem `-Sciezka` "
                     "i opcjonalnym `-Timeout` (domyślnie 30). Użyj atrybutu `[Parameter(Mandatory)]`."),
             max_tokens=900,
             evaluator=must_have([["function", "funkcja"], ["param"], ["mandatory"],
                                  ["sciezka"], ["timeout", "30"]]),
             expect="```powershell\nfunction Pobierz-Plik {\n  param(\n    "
                    "[Parameter(Mandatory=$true)][string]$Sciezka,\n    [int]$Timeout = 30\n  )\n}\n```")
]


def fill() -> None:
    register(_T)
