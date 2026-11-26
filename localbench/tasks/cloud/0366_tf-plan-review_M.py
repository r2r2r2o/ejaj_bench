"""tf-plan-review — Terraform: analiza planu (ryzyko)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="tf-plan-review", domain="terraform", difficulty=3, lang="pl",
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
