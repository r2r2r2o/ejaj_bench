# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-rzut
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""vec-rzut — Wektory: rzut prostopadły

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="vec-rzut", domain="wektory", level=3, lang="pl",
         title="Wektory: rzut prostopadły",
         prompt=("Oblicz rzut wektora b = [3, 1, 1] na kierunek a = [1, 2, 2]. "
                 "Format: `proj_a(b) = [x, y, z]`."),
         max_tokens=500,
         evaluator=seq([[7 / 9, 14 / 9, 14 / 9]], tol=2e-3),
         expect="proj = (7/9)·[1,2,2] = [0,7778, 1,5556, 1,5556].")
]


def fill() -> None:
    register(_T)
