"""msbuild-target — MSBuild: target i AfterTargets

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-target", domain="msbuild", difficulty=3, lang="pl", title="MSBuild: target i AfterTargets",
         prompt=("Napisz target `WypiszInfo`, który po zbudowaniu (`AfterTargets=\"Build\"`) wypisze wiadomość "
                 "z nazwą konfiguracji przez zadanie `Message` o ważności High. Zwróć plik w ```xml."),
         max_tokens=500,
         evaluator=kw([("target", ["<target"]), ("aftertargets", ["aftertargets", "build"]),
                       ("message", ["<message", "importance"]), ("konfiguracja", ["configuration"])]),
         expect='<Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" '
                'Text="Konfiguracja: $(Configuration)" /></Target>')
]


def fill() -> None:
    register(_T)
