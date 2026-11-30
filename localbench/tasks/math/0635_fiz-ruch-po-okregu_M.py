# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-ruch-po-okregu
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=4ec9599fc203d176
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""fiz-ruch-po-okregu — Fizyka: przyspieszenie dośrodkowe

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-ruch-po-okregu", domain="fizyka", level=3, lang="pl", title="Fizyka: przyspieszenie dośrodkowe",
         prompt=("Ciało porusza się po okręgu o promieniu 2 m z prędkością 6 m/s. Ile wynosi przyspieszenie "
                 "dośrodkowe? Format: `a = <liczba> m/s²`."),
         max_tokens=300,
         evaluator=has_num(18, 0.01, ["m/s", "18", "dośrodk", "dosrodk"]),
         expect="a = 18 m/s² (v²/r = 36/2).")
]


def fill() -> None:
    register(_T)
