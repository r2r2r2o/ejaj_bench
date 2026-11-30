# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-pulapka-klucz-w-kodzie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""azure-pulapka-klucz-w-kodzie — Pułapka Azure: klucz w kodzie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="azure-pulapka-klucz-w-kodzie", domain="azure", level=4,
             tags=STATIC + ["edge"],
             title="Pułapka Azure: klucz w kodzie",
             prompt=("W kodzie aplikacji jest `AccountKey=...` na sztywno. Dlaczego to złe i jak "
                     "to naprawić w Azure? Wskaż konkretną usługę."),
             max_tokens=700,
             evaluator=must_have([["key vault", "keyvault", "key-vault", "managed identity",
                                   "tozsamosci zarzadzanej"],
                                  ["kod", "repozytorium", "repo", "hardkod", "na sztywno"]]),
             expect="Sekret w kodzie trafia do repozytorium i historii gita. Naprawa: Azure Key "
                    "Vault + Managed Identity (aplikacja pobiera sekret bez hasła), ewentualnie "
                    "konfiguracja aplikacji z referencją do Key Vault.")
]


def fill() -> None:
    register(_T)
