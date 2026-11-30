# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-dotnet-cli
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""msbuild-dotnet-cli — MSBuild: dotnet CLI

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-dotnet-cli", domain="msbuild", level=1, lang="pl", title="MSBuild: dotnet CLI",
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
