# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-pulapka-srednia-szybkosci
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
"""mat-pulapka-srednia-szybkosci — Edge case: średnia prędkość

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-pulapka-srednia-szybkosci", domain="matematyka", level=5, lang="pl", tags=["edge"],
         title="Edge case: średnia prędkość",
         prompt=("Samochód przejechał 60 km z prędkością 60 km/h i wrócił z prędkością 30 km/h. "
                 "Jaka była średnia prędkość całej podróży? Format: `Średnia: <liczba> km/h`."),
         max_tokens=400,
         evaluator=has_num(40, 0.01, ["średnia", "srednia", "harmoniczn", "40"]),
         expect="Średnia: 40 km/h — to średnia harmoniczna (120 km / 3 h), nie arytmetyczna 45.")
]


def fill() -> None:
    register(_T)
