"""ps-blad-terminating — PowerShell: błędy terminating vs non-terminating

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-blad-terminating", domain="powershell", difficulty=3, tags=STATIC,
             title="PowerShell: błędy terminating vs non-terminating",
             prompt=("Wyjaśnij różnicę między błędem terminating i non-terminating w PowerShell. "
                     "Jak wymusić zatrzymanie skryptu na pierwszym błędzie?"),
             max_tokens=900,
             evaluator=must_have([["terminating"], ["non-terminating", "nonterminating"],
                                  ["erroractionpreference", "-ea", "stop", "try"]]),
             expect="Błąd terminating przerywa bieżący potok/skrypt, non-terminating tylko zgłasza "
                    "i leci dalej. Zatrzymanie wymusza `$ErrorActionPreference = 'Stop'` albo "
                    "`-ErrorAction Stop`. Sam try/catch nie zmienia błędu non-terminating w terminating; "
                    "po jego promocji catch może go obsłużyć i ponownie zgłosić lub zakończyć skrypt.")
]


def fill() -> None:
    register(_T)
