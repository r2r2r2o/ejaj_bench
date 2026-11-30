# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-pulapka-pojedyncze-cudzyslowy
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""ps-pulapka-pojedyncze-cudzyslowy — Pułapka PowerShell: cudzysłowy pojedyncze vs podwójne

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-pulapka-pojedyncze-cudzyslowy", domain="powershell", level=4,
             tags=STATIC + ["edge"],
             title="Pułapka PowerShell: cudzysłowy pojedyncze vs podwójne",
             prompt=("Jaka jest różnica między `'$env:PATH'` a `\"$env:PATH\"` w PowerShell? "
                     "Który zapis rozwinie zmienną i dlaczego?"),
             max_tokens=400,
             evaluator=must_have([["podwojn", "double", "\"", "rozwij", "interpolacj"],
                                  ["pojedyncz", "single", "'", "literaln", "doslown"]]),
             expect="Podwójne cudzysłowy rozwijają zmienne i wyrażenia (`\"$env:PATH\"` daje wartość), "
                    "pojedyncze są literalne (`'$env:PATH'` to dosłownie ten tekst).")
]


def fill() -> None:
    register(_T)
