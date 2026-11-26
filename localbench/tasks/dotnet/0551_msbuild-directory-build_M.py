"""msbuild-directory-build — MSBuild: Directory.Build.props

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-directory-build", domain="msbuild", difficulty=3, lang="pl", title="MSBuild: Directory.Build.props",
         prompt=("Po co jest `Directory.Build.props` i jak działa dziedziczenie? Podaj przykład pliku, który ustawia "
                 "`LangVersion` i `TreatWarningsAsErrors` dla wszystkich projektów w repozytorium. Plik w ```xml."),
         max_tokens=1150,
         evaluator=kw([("hierarchia", ["wyższ", "wyzsz", "katalog", "dziedzicz", "parent", "nadrzędn", "nadrzedn"]),
                       ("langversion", ["langversion"]), ("warnings", ["treatwarningsaserrors"]),
                       ("nadpisywanie", ["nadpisa", "override", "można", "moze"])]),
         expect="Plik w katalogu głównym jest automatycznie importowany przez wszystkie projekty poniżej; "
                "można go nadpisać w projekcie (import jest wczesny). Przykład: `<Project><PropertyGroup>"
                "<LangVersion>latest</LangVersion><TreatWarningsAsErrors>true</TreatWarningsAsErrors>"
                "</PropertyGroup></Project>`.")
]


def fill() -> None:
    register(_T)
