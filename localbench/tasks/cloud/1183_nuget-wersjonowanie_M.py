# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-wersjonowanie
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
"""nuget-wersjonowanie — NuGet: wersjonowanie semantyczne

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="nuget-wersjonowanie", domain="nuget", level=3, tags=STATIC,
             title="NuGet: wersjonowanie semantyczne",
             prompt=("Co oznaczają trzy liczby w wersji `2.4.1` i kiedy podnieść każdą z nich? "
                     "Wspomnij o zakresach wersji w PackageReference."),
             max_tokens=500,
             evaluator=must_have([["major"], ["minor"], ["patch"],
                                  ["zakres", "range", "kompatybiln"]]),
             expect="MAJOR.MINOR.PATCH: major przy zmianach niekompatybilnych, minor przy nowej "
                    "funkcjonalności zgodnej wstecz, patch przy poprawkach błędów. W "
                    "PackageReference zakres [2.4.1,3.0.0) oznacza minimalną wersję i brak "
                    "przejścia na kolejny major.")
]


def fill() -> None:
    register(_T)
