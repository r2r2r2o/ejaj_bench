# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-zera-silnia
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
"""u-top-zera-silnia — Matematyka: ile zer na końcu 100!

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-zera-silnia", domain="matematyka", level=5,
             title="Matematyka: ile zer na końcu 100!",
             prompt=(
                 "Ile zer na końcu ma zapis dziesiętny liczby 100! (silnia)? "
                 "Format: `Zer: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(24),
             expect="24. Zera biorą się z par 2·5, a piątek jest mniej: 100/5 + 100/25 "
                    "= 20 + 4 = 24. Pułapka: podać 20 i pominąć wielokrotności 25.",
             solution="Zer: 24")
]


def fill() -> None:
    register(_T)
