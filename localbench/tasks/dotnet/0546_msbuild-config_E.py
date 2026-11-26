"""msbuild-config — MSBuild: konfiguracje i warunki

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-config", domain="msbuild", difficulty=2, lang="pl", title="MSBuild: konfiguracje i warunki",
         prompt=("W `.csproj` ustaw w konfiguracji Debug symbol `DEBUG` i `<Optimize>false</Optimize>`, a w Release "
                 "`<Optimize>true</Optimize>` i usuwanie plików PDB. Użyj `Condition=\"'$(Configuration)' == '...'\"`.\n"
                 "Zwróć plik w ```xml."),
         max_tokens=1050,
         evaluator=kw([("condition", ["condition"]), ("debug", ["'debug'", "\"debug\""]),
                       ("release", ["'release'", "\"release\""]), ("optimize", ["optimize"]),
                       ("pdb", ["debugtype", "pdb", "debugsymbols"])]),
         expect='<PropertyGroup Condition="\'$(Configuration)\' == \'Debug\'"><Optimize>false</Optimize>'
                '<DefineConstants>DEBUG</DefineConstants></PropertyGroup> oraz w Release <Optimize>true</Optimize>'
                '<DebugType>none</DebugType>')
]


def fill() -> None:
    register(_T)
