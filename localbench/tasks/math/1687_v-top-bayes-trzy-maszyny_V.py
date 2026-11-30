# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-bayes-trzy-maszyny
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
"""v-top-bayes-trzy-maszyny — Statystyka: Bayes z trzema maszynami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-bayes-trzy-maszyny", domain="statystyka", level=5,
             title="Statystyka: Bayes z trzema maszynami",
             prompt=(
                 "Fabryka ma trzy maszyny produkujące odpowiednio 50%, 30% i 20% elementów. "
                 "Wadliwość: maszyna 1 — 1%, maszyna 2 — 2%, maszyna 3 — 5%. "
                 "Losowy element okazał się wadliwy. Jakie jest prawdopodobieństwo, "
                 "że pochodzi z maszyny 2? Podaj w procentach z dwoma miejscami po przecinku. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(28.57, tol=0.05),
             expect="28,57%. P(B|wada) = (0,30·0,02) / (0,50·0,01 + 0,30·0,02 + 0,20·0,05) "
                    "= 0,006 / 0,021 = 0,2857. Pułapka: podać wadliwość 2% zamiast wyniku Bayesa.",
             solution="P: 28.57%")
]


def fill() -> None:
    register(_T)
