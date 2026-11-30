# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-pole-trojkata
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=ef2d127de37b942b
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""vec-pole-trojkata — Wektory: pole trójkąta z wektorów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="vec-pole-trojkata", domain="wektory", level=3, lang="pl",
         title="Wektory: pole trójkąta z wektorów",
         prompt=("Pole trójkąta o wierzchołkach A = (0,0,0), B = (4,1,0), C = (2,3,0) to połowa długości "
                 "iloczynu wektorowego AB × AC. Podaj pole. Format: `Pole: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(5, 1e-6, ["pole", "trójkąt", "trojkat"]),
         expect="Pole: 5 (|AB × AC| = |[0, 0, 10]| = 10; 10/2).")
]


def fill() -> None:
    register(_T)
