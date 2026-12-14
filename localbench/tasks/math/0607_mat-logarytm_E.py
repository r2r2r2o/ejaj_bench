# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-logarytm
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
# forbidden_in_prompt_sha256=d4735e3a265e16ee
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-logarytm — Matematyka: logarytmy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import _WYWOLANIE_NARZEDZIA, has_num
from localbench.tasks._internal.single_answer import exact_decimal_result, keep_attributes

_EXACT_RESULT = exact_decimal_result(2)


def _logarithm_sum(text: str, reference: str = '') -> tuple[float, str]:
    if _WYWOLANIE_NARZEDZIA.search(text):
        return 0.0, 'wywołanie narzędzia zamiast odpowiedzi'
    return _EXACT_RESULT(text, reference)


_T: list[Task] = [
    Task(key="mat-logarytm", domain="matematyka", level=2, lang="pl", title="Matematyka: logarytmy",
         prompt=("Oblicz: log₂(32) + log₁₀(0,001). Format: `Wynik: <liczba>`."),
         max_tokens=350,
         evaluator=keep_attributes(_logarithm_sum, has_num(2, 1e-9, ["wynik", "log", "2"])),
         expect="Wynik: 2 (5 + (−3)).")
]


def fill() -> None:
    register(_T)
