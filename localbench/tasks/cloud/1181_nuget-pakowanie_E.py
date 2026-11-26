"""nuget-pakowanie — NuGet: utworzenie pakietu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="nuget-pakowanie", domain="nuget", difficulty=2, tags=STATIC,
             title="NuGet: utworzenie pakietu",
             prompt=("Jak utworzyć pakiet NuGet z biblioteki .NET? Podaj polecenie i wskaż, gdzie "
                     "definiuje się metadane (wersja, autor)."),
             max_tokens=900,
             evaluator=must_have([["dotnet pack"], ["csproj", "nuspec"],
                                  ["version", "wersj", "author", "autor"]]),
             expect="`dotnet pack -c Release` tworzy plik .nupkg. Metadane w .csproj: "
                    "<Version>1.2.3</Version>, <Authors>, <PackageId> (albo plik .nuspec).")
]


def fill() -> None:
    register(_T)
