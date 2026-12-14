# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-vhard-3-szeregi
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""mat-vhard-3-szeregi — Matematyka: suma szeregu geometrycznego

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import decimal_answer

_SUM = re.compile(r'\b(?:s|suma(?:\s+szeregu)?|wynik|odpowiedz)\s*(?:[:=]|\b(?:to|wynosi)\b)')


def _series_sum(text: str, _ref: str = '') -> tuple[float, str]:
    stated = re.sub(r'\bsuma\s+jest\s+dokładnie\b', 'suma =', text, flags=re.I)
    stated = re.sub(r',\s+choć\b', '. choć', stated, flags=re.I)
    return float(decimal_answer(stated, _SUM) == 1), 'szereg ma sumę dokładnie 1'

_T: list[Task] = [
    Task(key="mat-vhard-3-szeregi", domain="matematyka", level=5,
             title="Matematyka: suma szeregu geometrycznego",
             prompt=("Oblicz sumę nieskończonego szeregu: 3/4 + 3/16 + 3/64 + 3/256 + ... Podaj "
                     "wynik jako ułamek dziesiętny."),
             max_tokens=450,
              evaluator=_series_sum,
             expect="1. Szereg geometryczny o a = 3/4 i q = 1/4, suma = a/(1−q) = (3/4)/(3/4) = 1. "
                    "Uwaga: żaden wyraz ani iloraz nie jest równy wynikowi — nie da się go odczytać "
                    "z treści. Częsty błąd: „prawie 1, ale nie 1” albo 0,999.",
             solution="Szereg geometryczny: a = 3/4, q = 1/4, więc S = a/(1−q) = (3/4)/(3/4) = 1. "
                      "Suma jest dokładnie 1, choć żaden wyraz szeregu nie jest równy 1.")
]


def fill() -> None:
    register(_T)
