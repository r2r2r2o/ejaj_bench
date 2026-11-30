# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-cost-s3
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
"""aws-cost-s3 — Koszty: klasa storage S3

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="aws-cost-s3", domain="aws", level=3, lang="pl",
        title="Koszty: klasa storage S3",
        prompt=(
            "Masz 10 TB danych archiwalnych, dostępnych średnio raz w roku, przechowywanych 5 lat. "
            "Która klasa S3 jest najtańsza i jaki mechanizm trzeba skonfigurować, aby uniknąć opłat za "
            "wczesne usunięcie? Odpowiedz jednym lub dwoma zdaniami."
        ),
        max_tokens=350,
        evaluator=any_group([["glacier deep", "deep archive"], ["lifecycle", "cykl", "polityk"], ["minimaln", "90", "180", "wczesn", "retention"]]),
        expect="S3 Glacier Deep Archive + lifecycle policy świadoma minimalnego okresu przechowywania",
    )
]


def fill() -> None:
    register(_T)
