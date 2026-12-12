# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-urodziny-23
# verifier_kind=consistency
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
"""u-top-urodziny-23 — Statystyka: paradoks urodzin (23 osoby)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register


_REFERENCE = "P: 50,7%"


def _rounded_birthday_probability(text: str, _ref: str = '') -> tuple[float, str]:
    correct = bool(re.fullmatch(r'P\s*:\s*50[.,]7[ \t]*%', presentation_text(text), re.I))
    return float(correct), 'oczekiwano P: 50,7% (jeden wynik, jedno miejsce po przecinku)'

_T: list[Task] = [
    Task(key="u-top-urodziny-23", domain="statystyka", level=5,
             title="Statystyka: paradoks urodzin (23 osoby)",
             prompt=(
                 "W grupie 23 osób, jakie jest prawdopodobieństwo, że CO NAJMNIEJ dwie osoby mają "
                 "urodziny tego samego dnia (rok 365 dni, równomiernie)? Podaj w procentach "
                 "z jednym miejscem po przecinku. Format: `P: <liczba>%`"
             ),
             max_tokens=700,
              evaluator=_rounded_birthday_probability,
              expect=_REFERENCE, solution=_REFERENCE)
]


def fill() -> None:
    register(_T)
