# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-pulapka-timeout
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
"""wcf-pulapka-timeout — Pułapka WCF: domyślne timeouty

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wcf-pulapka-timeout", domain="wcf", level=4, tags=STATIC + ["edge"],
             title="Pułapka WCF: domyślne timeouty",
             prompt=("Klient WCF rzuca `TimeoutException` po ~1 minucie mimo sprawnego serwera. "
                     "Co jest przyczyną i jak zwiększyć limit?"),
             max_tokens=700,
             evaluator=must_have([["timeout"], ["sendtimeout", "receivetimeout",
                                               "openclose", "open", "close", "binding"]]),
             # F0539: po stronie klienta liczy się OperationTimeout/SendTimeout
             # (budżet na odpowiedź); minuta to domyślna bindu, nie diagnoza warstwy.
             expect="Po stronie klienta operację limituje OperationTimeout dziedziczony z SendTimeout "
                    "bindingu (budżet na odpowiedź; ReceiveTimeout klienta jest nieużywany); domyślne "
                    "timeouty w bindingu (1 minuta) są za krótkie. Zwiększ je w konfiguracji bindingu "
                    "albo w kodzie `binding.SendTimeout = TimeSpan.FromMinutes(5)` — ale to zmiana "
                    "budżetu, nie diagnoza wolnej warstwy.")
]


def fill() -> None:
    register(_T)
