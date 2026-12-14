# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-lodz-rozum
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""v-top-lodz-rozum — Matematyka: łódź z prądem i pod prąd

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import KM_PER_HOUR, exact_decimal_result

_CURRENT = re.compile(r'\b(?:prad|predkosc\s+pradu(?:\s+rzeki)?)\s*(?:[:=]|wynosi\b|to\b)')

_T: list[Task] = [
    Task(key="v-top-lodz-rozum", domain="matematyka", level=5,
             title="Matematyka: łódź z prądem i pod prąd",
             prompt=(
                 "Łódź płynie z prądem rzeki z prędkością 18 km/h względem brzegu, a pod prąd "
                 "12 km/h. Jaka jest prędkość prądu rzeki? Format: `Prąd: <liczba> km/h`"
             ),
             max_tokens=400,
             evaluator=exact_decimal_result(3, _CURRENT, unit=KM_PER_HOUR, base=number_is(3)),
             expect="3 km/h. v + c = 18, v − c = 12, więc 2c = 6, c = 3 (v = 15). "
                    "Pułapka: średnia (18+12)/2 = 15 to prędkość łódki w stojącej wodzie, nie prądu.",
             solution="Prąd: 3 km/h")
]


def fill() -> None:
    register(_T)
