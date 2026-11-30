# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-prostopadlosc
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
# forbidden_in_prompt_sha256=d2cbad71ff333de6
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""vec-prostopadlosc — Wektory: dobór parametru (prostopadłość)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="vec-prostopadlosc", domain="wektory", level=2, lang="pl",
         title="Wektory: dobór parametru (prostopadłość)",
         prompt=("Dla jakiego k wektory u = [2, k, 3] i v = [1, 2, −1] są prostopadłe? "
                 "Format: `k = <liczba>`."),
         max_tokens=300,
         evaluator=has_num(0.5, 1e-9, ["k", "0,5", "1/2"]),
         expect="k = 0,5 (u·v = 2 + 2k − 3 = 0).")
]


def fill() -> None:
    register(_T)
