# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-transpozycja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""mat-transpozycja — Macierze: transpozycja

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import seq

_T: list[Task] = [
    Task(key="mat-transpozycja", domain="macierze", level=1, lang="pl",
         title="Macierze: transpozycja",
         prompt="Podaj transpozycję macierzy [[1, 2, 3], [4, 5, 6]]. Format: `Aᵀ = [[..],[..],[..]]`.",
         max_tokens=300,
         evaluator=seq([[1, 4], [2, 5], [3, 6]]),
         expect="Aᵀ = [[1, 4], [2, 5], [3, 6]] (wiersze stają się kolumnami).")
]


def fill() -> None:
    register(_T)
