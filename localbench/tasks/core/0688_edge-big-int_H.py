# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-big-int
# verifier_kind=structured
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=9028dce6614eb1f7
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""edge-big-int — Edge case: silnia i duże liczby

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
import math

_T: list[Task] = [
    Task(key="edge-big-int", domain="kod", level=4, lang="pl", tags=["edge"],
         title="Edge case: silnia i duże liczby",
         prompt=("Ile cyfr ma 1000! (silnia)? Odpowiedz liczbą (użyj `math.lgamma` albo `len(str(...))`). "
                 "Format: `Cyfr: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(2568, 1e-9, ["cyfr", "2568"]),
         expect="Cyfr: 2568.")
]


def fill() -> None:
    register(_T)
