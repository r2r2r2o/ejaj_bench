# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-odchylenie
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""stat-odchylenie — Statystyka: odchylenie standardowe

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="stat-odchylenie", domain="statystyka", level=3, lang="pl", title="Statystyka: odchylenie standardowe",
         prompt=("Zbiór: 2, 4, 4, 4, 5, 5, 7, 9. Podaj odchylenie standardowe populacyjne (σ, nie z próby). "
                 "Format: `σ = <liczba>` z 2 miejscami."),
         max_tokens=500,
         evaluator=has_num(2.0, 0.01, ["σ", "sigma", "odchyl"]),
         expect="σ = 2 (średnia 5, suma kwadratów odchyleń 32, /8 = 4, √4 = 2).")
]


def fill() -> None:
    register(_T)
