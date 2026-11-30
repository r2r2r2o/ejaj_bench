# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-parametry-obowiazkowe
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
"""ps-parametry-obowiazkowe — PowerShell: parametry funkcji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-parametry-obowiazkowe", domain="powershell", level=2, tags=STATIC,
             title="PowerShell: parametry funkcji",
             prompt=("Napisz funkcję PowerShell `Pobierz-Plik` z obowiązkowym parametrem `-Sciezka` "
                     "i opcjonalnym `-Timeout` (domyślnie 30). Użyj atrybutu `[Parameter(Mandatory)]`."),
             max_tokens=900,
             evaluator=must_have([["function", "funkcja"], ["param"], ["mandatory"],
                                  ["sciezka"], ["timeout", "30"]]),
             expect="```powershell\nfunction Pobierz-Plik {\n  param(\n    "
                    "[Parameter(Mandatory=$true)][string]$Sciezka,\n    [int]$Timeout = 30\n  )\n}\n```")
]


def fill() -> None:
    register(_T)
