# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-blad-terminating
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
"""ps-blad-terminating — PowerShell: błędy terminating vs non-terminating

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-blad-terminating", domain="powershell", level=3, tags=STATIC,
             title="PowerShell: błędy terminating vs non-terminating",
             prompt=("Wyjaśnij różnicę między błędem terminating i non-terminating w PowerShell. "
                     "Jak wymusić zatrzymanie skryptu na pierwszym błędzie?"),
             max_tokens=900,
             evaluator=must_have([["terminating"], ["non-terminating", "nonterminating"],
                                  ["erroractionpreference", "-ea", "stop", "try"]]),
             expect="Błąd terminating przerywa bieżący potok/skrypt, non-terminating tylko zgłasza "
                    "i leci dalej. Zatrzymanie wymusza `$ErrorActionPreference = 'Stop'` albo "
                    "`-ErrorAction Stop`. Sam try/catch nie zmienia błędu non-terminating w terminating; "
                    "po jego promocji catch może go obsłużyć i ponownie zgłosić lub zakończyć skrypt.")
]


def fill() -> None:
    register(_T)
