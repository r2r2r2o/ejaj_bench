# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-bigquery-zapytanie
# verifier_kind=rubric_judge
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
"""gcp-bigquery-zapytanie — GCP: zapytanie w BigQuery

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="gcp-bigquery-zapytanie", domain="gcp", level=2, tags=STATIC,
             title="GCP: zapytanie w BigQuery",
             prompt=("Napisz zapytanie BigQuery, które policzy liczbę wierszy w tabeli "
                     "`projekt.dataset.tabela` i pogrupuje po kolumnie `kraj`. Wspomnij o "
                     "rozliczaniu za skanowane dane."),
             max_tokens=350,
             evaluator=must_have([["select"], ["count"], ["group by"], ["scan", "skanowan", "bytes"]]),
             expect="`SELECT kraj, COUNT(*) AS n FROM projekt.dataset.tabela GROUP BY kraj`. "
                    "BigQuery liczy za bajty skanowane — pomaga partycjonowanie, klastrowanie i "
                    "wybieranie tylko potrzebnych kolumn (unikaj `SELECT *`).")
]


def fill() -> None:
    register(_T)
