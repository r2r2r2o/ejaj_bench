# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-wiek-ojciec-syn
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
"""v-top-wiek-ojciec-syn — Matematyka: wiek ojca i syna (układ równań)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-wiek-ojciec-syn", domain="matematyka", level=5,
             title="Matematyka: wiek ojca i syna (układ równań)",
             prompt=(
                 "Ojciec jest obecnie trzy razy starszy od syna. Za 12 lat będzie od niego "
                 "dwa razy starszy. Ile lat ma obecnie ojciec? Format: `Ojciec: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(36),
             expect="36 lat. Układ: o = 3s oraz o + 12 = 2(s + 12). Stąd 3s + 12 = 2s + 24, "
                    "czyli s = 12 i o = 36. Sprawdzenie: 48 = 2 · 24. Pułapka: 24 (syn) "
                    "podawany zamiast ojca.",
             solution="Ojciec: 36")
]


def fill() -> None:
    register(_T)
