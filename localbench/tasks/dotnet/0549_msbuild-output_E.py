"""msbuild-output — MSBuild: OutputPath i RuntimeIdentifier

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-output", domain="msbuild", difficulty=2, lang="pl", title="MSBuild: OutputPath i RuntimeIdentifier",
         prompt=("Czym różni się `OutputPath` od `PublishDir`? Jak ustawić build pod `linux-x64` i self-contained? "
                 "Podaj właściwości (XML), które trzeba wpisać. Maksymalnie 4 zdania."),
         max_tokens=450,
         evaluator=kw([("outputpath", ["outputpath", "bin", "artefakt build"]),
                       ("publishdir", ["publishdir", "publish", "gotow"]),
                       ("rid", ["runtimeidentifier", "linux-x64"]),
                       ("selfcontained", ["selfcontained", "true"])]),
         expect="OutputPath to katalog wyników zwykłego builda (bin/.../), PublishDir to katalog gotowej aplikacji "
                "z `dotnet publish`. Dla linux-x64 self-contained: `<RuntimeIdentifier>linux-x64</RuntimeIdentifier>` "
                "i `<SelfContained>true</SelfContained>` w PropertyGroup.")
]


def fill() -> None:
    register(_T)
