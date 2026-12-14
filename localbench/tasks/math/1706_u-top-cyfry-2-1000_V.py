# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-cyfry-2-1000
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
"""u-top-cyfry-2-1000 — Matematyka: suma cyfr liczby 2^1000

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import exact_integer_answer

_SUM = re.compile(r'\bsuma(?:\s+cyfr)?\s*(?:[:=]|wynosi\b|to\b)')

_T: list[Task] = [
    Task(key="u-top-cyfry-2-1000", domain="matematyka", level=5,
             title="Matematyka: suma cyfr liczby 2^1000",
             prompt=(
                 "Podaj sumę cyfr liczby 2^1000 (zapisanej dziesiętnie). "
                 "Format: `Suma: <liczba>`"
             ),
             max_tokens=400,
             evaluator=exact_integer_answer(number_is(1366), _SUM),
             expect="1366. 2^1000 ma 302 cyfry; suma ich wartości to 1366. "
                    "Pułapka: model liczący w float dostanie przybliżenie i złą sumę cyfr — "
                    "trzeba użyć liczb całkowitych dowolnej precyzji.",
             solution="Suma: 1366")
]


def fill() -> None:
    register(_T)
