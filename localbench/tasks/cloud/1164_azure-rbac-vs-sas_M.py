# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-rbac-vs-sas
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
"""azure-rbac-vs-sas — Azure: RBAC vs SAS

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="azure-rbac-vs-sas", domain="azure", level=3, tags=STATIC,
             title="Azure: RBAC vs SAS",
             prompt=("Czym różni się kontrola dostępu RBAC od SAS w Azure Storage? Kiedy użyć "
                     "której i jakie są zagrożenia?"),
             max_tokens=900,
             evaluator=must_have([["rbac"], ["sas"], ["rol", "role", "uprawnien", "permission"]]),
             expect="RBAC przypisuje role do tożsamości (użytkownik/principal) na poziomie zasobu "
                    "i działa przez Entra ID. SAS to podpisany token z ograniczonym zakresem i "
                    "czasem — wygodny dla klientów zewnętrznych, ale wyciek tokenu = dostęp do "
                    "danych do końca ważności.")
]


def fill() -> None:
    register(_T)
