"""nuget-restore — NuGet: przywracanie pakietów (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="nuget-restore", domain="nuget", difficulty=1, tags=STATIC,
             title="NuGet: przywracanie pakietów (banalne)",
             prompt=("Do czego służy `dotnet restore` i czym różni się od `dotnet build`?"),
             max_tokens=350,
             evaluator=must_have([["restore"],
                                  ["pakiet", "package", "zaleznosci", "dependencies"],
                                  ["build", "kompil"]]),
             expect="`dotnet restore` pobiera pakiety NuGet wymagane przez projekt (tworzy "
                    "obj/project.assets.json). `dotnet build` dodatkowo kompiluje kod — "
                    "i domyślnie wykonuje restore, jeśli go brakuje.")
]


def fill() -> None:
    register(_T)
