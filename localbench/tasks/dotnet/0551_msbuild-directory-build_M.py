# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-directory-build
# verifier_kind=consistency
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
"""msbuild-directory-build — MSBuild: Directory.Build.props

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-directory-build", domain="msbuild", level=3, lang="pl", title="MSBuild: Directory.Build.props",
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
