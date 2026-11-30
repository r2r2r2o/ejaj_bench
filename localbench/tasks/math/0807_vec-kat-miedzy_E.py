# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-kat-miedzy
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=811786ad1ae74adf
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""vec-kat-miedzy — Wektory: kąt między wektorami

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="vec-kat-miedzy", domain="wektory", level=2, lang="pl",
         title="Wektory: kąt między wektorami",
         prompt=("Jaki kąt tworzą wektory a = [1, 0, 0] i b = [1, 1, 0]? Podaj w stopniach. "
                 "Format: `Kąt: <liczba>°`."),
         max_tokens=400,
         evaluator=has_num(45, 1e-6, ["kąt", "kat", "45"]),
         expect="Kąt: 45° (cos = 1/√2).")
]


def fill() -> None:
    register(_T)
