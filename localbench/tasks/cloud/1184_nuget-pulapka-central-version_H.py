"""nuget-pulapka-central-version — Pułapka NuGet: rozjechane wersje pakietów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="nuget-pulapka-central-version", domain="nuget", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka NuGet: rozjechane wersje pakietów",
             prompt=("W solucji z wieloma projektami różne projekty używają różnych wersji tego "
                     "samego pakietu. Jak to ujednolicić w nowoczesnym .NET?"),
             max_tokens=800,
             evaluator=must_have([["central package management", "directory.packages.props",
                                   "directory.packages"],
                                  ["managepackagescentrally", "wersj", "version"]]),
             expect="Central Package Management: plik Directory.Packages.props z "
                    "<ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>, "
                    "a w projektach <PackageReference Include=\"X\" /> bez Version — wersja "
                    "zdefiniowana raz w Directory.Packages.props.")
]


def fill() -> None:
    register(_T)
