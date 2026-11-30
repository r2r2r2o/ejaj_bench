# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-edge-exit-code
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""linux-edge-exit-code — Edge case: kod wyjścia w potoku

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.shard07_review import pipefail

_T: list[Task] = [
    Task(key="linux-edge-exit-code", domain="linux", level=2, lang="pl", tags=["edge"],
         title="Edge case: kod wyjścia w potoku",
         prompt=("`set -o pipefail` — co zmienia i dlaczego bez niego `cmd | tee log` może zwrócić 0 mimo błędu? "
                 "Podaj status, który zwraca potok domyślnie. Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=pipefail,
         expect="Domyślnie status potoku to status ostatniego polecenia (`tee`). "
                "Z pipefail potok zwraca status ostatniego od prawej polecenia, które zakończyło "
                "się niezerowo, a zero, gdy wszystkie się powiodły.")
]


def fill() -> None:
    register(_T)
