# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tf-plan-review
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""tf-plan-review — Terraform: analiza planu (ryzyko)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="tf-plan-review", domain="terraform", level=3, lang="pl",
        title="Terraform: analiza planu (ryzyko)",
        prompt=(
            "W `terraform plan` widzisz: `~ aws_db_instance.main` — `engine_version: \"15.4\" -> \"16.1\"` oraz "
            "`-/+ aws_db_instance.main` z adnotacją `must be replaced` dla `storage_type`. "
            "Wyjaśnij, które zmiany wymagają downtime i co zrobić przed zastosowaniem planu (2-3 zdania)."
        ),
        max_tokens=450,
        evaluator=any_group([["replace", "zastąp", "odtworz", "utrat"], ["snapshot", "kopia", "backup"], ["downtime", "przerw", "maintenance", "okno"]]),
        expect="replace = utrata/downtime; snapshot przed; okno serwisowe",
    )
]


def fill() -> None:
    register(_T)
