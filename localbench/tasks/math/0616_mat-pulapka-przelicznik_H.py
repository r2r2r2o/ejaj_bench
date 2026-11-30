# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-pulapka-przelicznik
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=ad57366865126e55
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-pulapka-przelicznik — Edge case: jednostki i jednostki czasu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-pulapka-przelicznik", domain="matematyka", level=4, lang="pl", tags=["edge"],
         title="Edge case: jednostki i jednostki czasu",
         prompt=("Pociąg jedzie 90 km/h. Ile metrów przejedzie w ciągu 4 sekund? Format: `Odległość: <liczba> m`."),
         max_tokens=350,
         evaluator=has_num(100, 0.01, ["m", "metr", "100"]),
         expect="100 m (90 km/h = 25 m/s; 25·4 = 100).")
]


def fill() -> None:
    register(_T)
