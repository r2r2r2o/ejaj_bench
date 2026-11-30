# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-swobodny-spadek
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
# forbidden_in_prompt_sha256=4e07408562bedb8b
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""fiz-swobodny-spadek — Fizyka: swobodny spadek

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-swobodny-spadek", domain="fizyka", level=2, lang="pl", title="Fizyka: swobodny spadek",
         prompt=("Ciało spada swobodnie z 45 m (g = 10 m/s², pomijamy opór). Po jakim czasie uderzy w ziemię? "
                 "Format: `t = <liczba> s`."),
         max_tokens=300,
         evaluator=has_num(3, 0.01, ["s", "3", "sekund"]),
         expect="t = 3 s (h = ½gt² → 45 = 5t²).")
]


def fill() -> None:
    register(_T)
