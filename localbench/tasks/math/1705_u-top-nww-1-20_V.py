# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-nww-1-20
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
"""u-top-nww-1-20 — Matematyka: najmniejsza liczba podzielna przez 1..20

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import exact_integer_answer

_LABEL = re.compile(r'\b(?:liczba|wynik|odpowiedz)\s*(?:[:=]|\b(?:to|wynosi)\b)')

_T: list[Task] = [
    Task(key="u-top-nww-1-20", domain="matematyka", level=5,
             title="Matematyka: najmniejsza liczba podzielna przez 1..20",
             prompt=(
                 "Podaj najmniejszą liczbę całkowitą dodatnią podzielną bez reszty przez KAŻDĄ "
                 "liczbę od 1 do 20. Format: `Liczba: <liczba>`"
             ),
             max_tokens=400,
              evaluator=exact_integer_answer(number_is(232792560), _LABEL),
             expect="232792560 = NWW(1..20) = 2^4 · 3^2 · 5 · 7 · 11 · 13 · 17 · 19. "
                    "Nie wystarczy 20! — chodzi o NAJMNIEJSZĄ taką liczbę.",
             solution="Liczba: 232792560")
]


def fill() -> None:
    register(_T)
