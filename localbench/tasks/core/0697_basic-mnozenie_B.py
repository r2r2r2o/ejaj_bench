# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-mnozenie
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":600,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=5ec1a0c99d428601
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""basic-mnozenie — Matematyka: mnożenie

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import exact_decimal_result, keep_attributes

_T: list[Task] = [
    Task(key="basic-mnozenie", domain="matematyka", level=1, lang="pl", title="Matematyka: mnożenie",
         prompt="Ile to 12 × 12? Format: `Wynik: <liczba>`.",
          max_tokens=150,
          evaluator=keep_attributes(exact_decimal_result(144), has_num(144, 1e-9, ["wynik", "144"])),
          expect="Wynik: 144.")
]


def fill() -> None:
    register(_T)
