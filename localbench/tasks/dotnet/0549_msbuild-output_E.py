# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-output
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""msbuild-output — MSBuild: OutputPath i RuntimeIdentifier

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-output", domain="msbuild", level=2, lang="pl", title="MSBuild: OutputPath i RuntimeIdentifier",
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
