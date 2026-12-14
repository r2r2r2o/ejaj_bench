# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-drogi-siatka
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
"""u-top-drogi-siatka — Matematyka: drogi w siatce 20×20

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import exact_integer_answer

_LABEL = re.compile(r'\b(?:drog|liczba\s+drog|wynik|odpowiedz)\s*(?:[:=]|\b(?:to|wynosi)\b)')

_T: list[Task] = [
    Task(key="u-top-drogi-siatka", domain="matematyka", level=5,
             title="Matematyka: drogi w siatce 20×20",
             prompt=(
                 "Ile najkrótszych dróg (tylko w prawo i w górę) prowadzi z lewego dolnego rogu "
                 "do prawego górnego rogu siatki 20×20 kratek? Format: `Dróg: <liczba>`"
             ),
             max_tokens=400,
              evaluator=exact_integer_answer(number_is(137846528820), _LABEL),
             expect="137846528820 = C(40,20). Po drodze musi być 20 kroków w prawo i 20 w górę — "
                    "liczymy permutacje multizbioru. Pułapka: 2^40 albo 20·20.",
             solution="Dróg: 137846528820")
]


def fill() -> None:
    register(_T)
