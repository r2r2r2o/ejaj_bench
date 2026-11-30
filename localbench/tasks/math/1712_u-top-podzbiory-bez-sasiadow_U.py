# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-podzbiory-bez-sasiadow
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
"""u-top-podzbiory-bez-sasiadow — Algorytmika: podzbiory bez dwóch kolejnych liczb

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-podzbiory-bez-sasiadow", domain="algorytmika", level=6,
             title="Algorytmika: podzbiory bez dwóch kolejnych liczb",
             prompt=(
                 "Ile podzbiorów zbioru {1, 2, ..., 12} NIE zawiera dwóch liczb kolejnych? "
                 "Format: `Podzbiorów: <liczba>`"
             ),
             max_tokens=450,
             evaluator=number_is(377),
             expect="377. Ciąg Fibonacciego: f(n) = f(n−1) + f(n−2), z f(1) = 2 (pusty i {1}) "
                    "oraz f(2) = 3. Dla n = 12 daje 377. Pułapka: 2^12 = 4096 (bez warunku) "
                    "albo 233 (przesunięty indeks).",
             solution="Podzbiorów: 377")
]


def fill() -> None:
    register(_T)
