# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-restore
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""nuget-restore — NuGet: przywracanie pakietów (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="nuget-restore", domain="nuget", level=1, tags=STATIC,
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
