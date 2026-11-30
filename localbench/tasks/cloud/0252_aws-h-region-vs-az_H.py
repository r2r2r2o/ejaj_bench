# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-h-region-vs-az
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
"""aws-h-region-vs-az — AWS: region a strefa dostępności (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-h-region-vs-az", domain="aws", level=4, tags=["edge", "statyczna"],
             title="AWS: region a strefa dostępności (hard)",
             prompt=(
                 "Architekt proponuje „replikację między strefami dostępności, żeby przetrwać "
                 "awarię regionu”. Co jest w tym rozumowaniu błędne?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["region", "regionie", "regionu"],
                 ["strefa dostępności", "strefy dostępności", "strefach dostępności", "az", "availability zone"],
                 ["awaria regionu", "awarii regionu", "cały region", "caly region", "region pada"],
                 ["inny region", "drugi region", "cross-region", "między regionami", "replikacja do innego"],
             ]),
             solution=(
                 "Strefy dostępności leżą w JEDNYM regionie, więc replikacja między nimi chroni "
                 "tylko przed awarią pojedynczej strefy (AZ), a nie przed awarią regionu. Żeby "
                 "przetrwać awarię regionu, trzeba replikować do innego regionu (cross-region) — "
                 "strefy dostępności to izolowane centra danych, ale w tym samym regionie."
             ),
             expect="AZ są w jednym regionie; awaria regionu wymaga replikacji cross-region.")
]


def fill() -> None:
    register(_T)
