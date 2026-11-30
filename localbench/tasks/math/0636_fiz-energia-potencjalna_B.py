# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-energia-potencjalna
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=27badc983df1780b
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""fiz-energia-potencjalna — Fizyka: energia potencjalna

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-energia-potencjalna", domain="fizyka", level=1, lang="pl", title="Fizyka: energia potencjalna",
         prompt=("Ciało 5 kg na wysokości 4 m (g = 10). Energia potencjalna? Format: `Ep = <liczba> J`."),
         max_tokens=450,
         evaluator=has_num(200, 0.01, ["j", "200"]),
         expect="Ep = 200 J (mgh).")
]


def fill() -> None:
    register(_T)
