"""msbuild-dotnet-cli — MSBuild: dotnet CLI

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-dotnet-cli", domain="msbuild", difficulty=1, lang="pl", title="MSBuild: dotnet CLI",
         prompt=("Podaj polecenia `dotnet`: (1) nowa aplikacja konsolowa w katalogu `app`, (2) dodanie pakietu "
                 "`Newtonsoft.Json` w wersji 13.0.3, (3) build w Release, (4) uruchomienie testów. "
                 "Cztery linie w ```bash."),
         max_tokens=400,
         evaluator=kw([("new console", ["dotnet new console"]), ("add package", ["dotnet add", "package"]),
                       ("build release", ["dotnet build", "-c release", "--configuration release"]),
                       ("test", ["dotnet test"])]),
         expect="dotnet new console -o app ; dotnet add package Newtonsoft.Json --version 13.0.3 ; "
                "dotnet build -c Release ; dotnet test")
]


def fill() -> None:
    register(_T)
