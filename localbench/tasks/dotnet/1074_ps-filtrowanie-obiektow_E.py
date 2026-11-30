# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-filtrowanie-obiektow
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
"""ps-filtrowanie-obiektow — PowerShell: Where-Object

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-filtrowanie-obiektow", domain="powershell", level=2, tags=STATIC,
             title="PowerShell: Where-Object",
             prompt=("Napisz polecenie PowerShell, które znajdzie procesy zużywające więcej niż 100 MB "
                     "pamięci i wypisze ich nazwę oraz wartość WorkingSet. Wyjaśnij, dlaczego "
                     "PowerShell porównuje obiekty, a nie tekst."),
             max_tokens=500,
             evaluator=must_have([["where-object", "?"], ["workingset"],
                                  ["obiekt", "object"]]),
             expect="`Get-Process | Where-Object { $_.WorkingSet -gt 100MB } | "
                    "Select-Object Name, WorkingSet`. PowerShell operuje na obiektach .NET, więc "
                    "`$_.WorkingSet` to liczba, a nie tekst do parsowania.")
]


def fill() -> None:
    register(_T)
