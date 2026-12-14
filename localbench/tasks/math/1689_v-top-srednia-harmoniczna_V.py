# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-srednia-harmoniczna
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""v-top-srednia-harmoniczna — Matematyka: średnia prędkość na trzech odcinkach

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import KM_PER_HOUR, exact_decimal_result

_AVERAGE = re.compile(r'\bsrednia(?:\s+predkosc|\s+harmoniczna)?\s*(?:[:=]|wynosi\b|to\b)')

_T: list[Task] = [
    Task(key="v-top-srednia-harmoniczna", domain="matematyka", level=5,
             title="Matematyka: średnia prędkość na trzech odcinkach",
             prompt=(
                 "Kierowca przejechał trzy RÓWNE odcinki trasy z prędkościami 12, 20 i 30 km/h. "
                 "Jaka była średnia prędkość całej podróży? Format: `Średnia: <liczba> km/h`"
             ),
             max_tokens=450,
             evaluator=exact_decimal_result(18, _AVERAGE, unit=KM_PER_HOUR, base=number_is(18)),
             expect="18 km/h. Średnia harmoniczna: 3/(1/12 + 1/20 + 1/30) = 3/(5/60 + 3/60 + 2/60) "
                    "= 3/(10/60) = 18. Wynik NIE występuje w treści — trzeba go policzyć. "
                    "Pułapka: średnia arytmetyczna 20,67 km/h jest błędna, bo odcinki zajmują "
                    "różny czas.",
             solution="Średnia harmoniczna: 3/(1/12 + 1/20 + 1/30) = 3/(5/60 + 3/60 + 2/60) "
                      "= 3/(10/60) = 3·6 = 18 km/h. Średnia: 18 km/h")
]


def fill() -> None:
    register(_T)
