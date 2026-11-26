"""nuget-wersjonowanie — NuGet: wersjonowanie semantyczne

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="nuget-wersjonowanie", domain="nuget", difficulty=3, tags=STATIC,
             title="NuGet: wersjonowanie semantyczne",
             prompt=("Co oznaczają trzy liczby w wersji `2.4.1` i kiedy podnieść każdą z nich? "
                     "Wspomnij o zakresach wersji w PackageReference."),
             max_tokens=500,
             evaluator=must_have([["major"], ["minor"], ["patch"],
                                  ["zakres", "range", "kompatybiln"]]),
             expect="MAJOR.MINOR.PATCH: major przy zmianach niekompatybilnych, minor przy nowej "
                    "funkcjonalności zgodnej wstecz, patch przy poprawkach błędów. W "
                    "PackageReference zakres [2.4.1,3.0.0) oznacza minimalną wersję i brak "
                    "przejścia na kolejny major.")
]


def fill() -> None:
    register(_T)
