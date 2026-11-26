"""ps-podstawy — PowerShell: cmdlety i potoki (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-podstawy", domain="powershell", difficulty=1, tags=STATIC,
             title="PowerShell: cmdlety i potoki (banalne)",
             prompt=("Czym jest cmdlet w PowerShell i jak działa potok (`|`)? Podaj przykład "
                     "polecenia, które wypisze 5 największych plików w katalogu."),
             max_tokens=700,
             evaluator=must_have([["cmdlet"], ["|", "potok", "pipeline"], ["get-childitem", "gci", "ls"]]),
             expect="Cmdlet to polecenie PowerShell (czasownik-rzeczownik, np. Get-ChildItem). Potok `|` "
                    "przekazuje obiekt wyjściowy do następnego polecenia, np. "
                    "`Get-ChildItem -File | Sort-Object Length -Descending | Select-Object -First 5`.")
]


def fill() -> None:
    register(_T)
