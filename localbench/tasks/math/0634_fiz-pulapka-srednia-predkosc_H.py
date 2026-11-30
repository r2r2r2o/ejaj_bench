# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-pulapka-srednia-predkosc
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
# forbidden_in_prompt_sha256=f5ca38f748a1d6ea
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""fiz-pulapka-srednia-predkosc — Edge case: prędkość średnia a średnia prędkości

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-pulapka-srednia-predkosc", domain="fizyka", level=4, lang="pl", tags=["edge"],
         title="Edge case: prędkość średnia a średnia prędkości",
         prompt=("Rowerzysta jedzie 30 km z 15 km/h i 30 km z 30 km/h. Podaj prędkość średnią (nie średnią "
                 "prędkości). Format: `v_śr = <liczba> km/h`."),
         max_tokens=400,
         evaluator=has_num(20, 0.01, ["km/h", "20", "harmoniczn"]),
         expect="v_śr = 20 km/h (60 km / 3 h).")
]


def fill() -> None:
    register(_T)
