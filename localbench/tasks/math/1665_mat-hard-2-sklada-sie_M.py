# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-hard-2-sklada-sie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""mat-hard-2-sklada-sie — Matematyka: wzrost i spadek o ten sam procent

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import exact_decimal_result

_CHANGE = re.compile(r'\b(?:(?:zmiana|wynik|odpowiedz)\s*[:=]|spadek o\b)')

_T: list[Task] = [
    Task(key="mat-hard-2-sklada-sie", domain="matematyka", level=3,
             title="Matematyka: wzrost i spadek o ten sam procent",
             prompt=("Cena akcji wzrosła o 25%, a potem spadła o 25%. O ile procent zmieniła się "
                     "cena względem początkowej? Podaj wynik ze znakiem (np. -10 dla spadku o 10%)."),
             max_tokens=400,
             evaluator=exact_decimal_result(
                 Fraction(-25, 4), _CHANGE, unit=r'\\?%|procent',
                 base=number_is(-6.25, tol=0.05),
             ),
             expect="−6,25%. 100 × 1,25 = 125; 125 × 0,75 = 93,75. Spadek o 6,25%, nie powrót "
                    "do 100 — bo 25% liczone jest od większej podstawy.",
             solution="Start 100. Po wzroście 125. Spadek 25% od 125 to 31,25, więc zostaje 93,75. "
                      "Zmiana: (93,75 − 100)/100 = −6,25%. Procenty nie są symetryczne, bo mają "
                      "różne podstawy.")
]


def fill() -> None:
    register(_T)
