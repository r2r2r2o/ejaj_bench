# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-pulapka-central-version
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
"""nuget-pulapka-central-version — Pułapka NuGet: rozjechane wersje pakietów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="nuget-pulapka-central-version", domain="nuget", level=4,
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
