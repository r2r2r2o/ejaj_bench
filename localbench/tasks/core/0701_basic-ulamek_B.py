# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-ulamek
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""basic-ulamek — Matematyka: ułamek

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.answer_fields import agreed, labelled_values, scalar
from fractions import Fraction


def _fraction(text: str, _ref: str = '') -> tuple[float, str]:
    values = labelled_values(text, ('wynik',)).get('wynik', [])
    value = agreed(values, lambda s: scalar(s, reduced_fraction=True))
    return float(value == Fraction(7, 8)), 'ułamek nieskracalny w polu Wynik'

_T: list[Task] = [
    Task(key="basic-ulamek", domain="matematyka", level=1, lang="pl", title="Matematyka: ułamek",
         prompt="Ile to 3/4 + 1/8? Podaj ułamek nieskracalny. Format: `Wynik: <ułamek>`.",
         max_tokens=150, evaluator=_fraction, expect="Wynik: 7/8.")
]


def fill() -> None:
    register(_T)
