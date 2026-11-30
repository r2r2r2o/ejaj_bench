# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-pakowanie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""nuget-pakowanie — NuGet: utworzenie pakietu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="nuget-pakowanie", domain="nuget", level=2, tags=STATIC,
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
