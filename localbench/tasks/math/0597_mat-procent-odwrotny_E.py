# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-procent-odwrotny
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=48449a14a4ff7d79
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-procent-odwrotny — Matematyka: procent odwrotny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-procent-odwrotny", domain="matematyka", level=2, lang="pl", title="Matematyka: procent odwrotny",
         prompt=("Cena po podwyżce o 20% wynosi 96 zł. Jaka była cena przed podwyżką? "
                 "Format: `Cena: <kwota> zł`."),
         max_tokens=250,
         evaluator=has_num(80, 0.001, ["zł", "zl", "cena"]),
         expect="Cena: 80 zł (x·1,2 = 96 → x = 80).")
]


def fill() -> None:
    register(_T)
