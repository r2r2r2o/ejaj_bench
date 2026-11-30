# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-droga-hamowania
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
# forbidden_in_prompt_sha256=d59eced1ded07f84
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""fiz-droga-hamowania — Fizyka: droga hamowania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-droga-hamowania", domain="fizyka", level=2, lang="pl", title="Fizyka: droga hamowania",
         prompt=("Samochód jadący 20 m/s hamuje z przyspieszeniem −5 m/s². Jaką drogę przejedzie do zatrzymania? "
                 "Format: `Droga: <liczba> m`."),
         max_tokens=400,
         evaluator=has_num(40, 0.01, ["droga", "m", "40"]),
         expect="Droga: 40 m (s = v²/(2a) = 400/10).")
]


def fill() -> None:
    register(_T)
