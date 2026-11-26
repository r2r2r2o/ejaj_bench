"""msbuild-csproj — MSBuild: minimalny csproj

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-csproj", domain="msbuild", difficulty=1, lang="pl", title="MSBuild: minimalny csproj",
         prompt=("Napisz minimalny plik `.csproj` dla biblioteki .NET 9 z włączonym nullable i implicit usings. "
                 "Zwróć plik w ```xml."),
         max_tokens=400,
         evaluator=kw([("sdk", ["<sdk=", "microsoft.net.sdk"]), ("targetframework", ["targetframework", "net9.0"]),
                       ("nullable", ["nullable", "enable"]), ("implicit usings", ["implicitusings", "implicit usings"])]),
         expect='<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net9.0</TargetFramework>'
                '<Nullable>enable</Nullable><ImplicitUsings>enable</ImplicitUsings></PropertyGroup></Project>')
]


def fill() -> None:
    register(_T)
