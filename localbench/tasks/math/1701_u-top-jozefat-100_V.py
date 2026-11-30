# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-jozefat-100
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
"""u-top-jozefat-100 — Algorytmika: Józefat z 100 osobami i krokiem 7

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-jozefat-100", domain="algorytmika", level=5,
             title="Algorytmika: Józefat z 100 osobami i krokiem 7",
             prompt=(
                 "100 osób w kręgu. Eliminujemy co 7. osobę, licząc dalej od następnej. "
                 "Który numer (liczony od 1) przeżyje? Format: `Ocalały: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(50),
             expect="50. Rekurencja J(n,k) = (J(n−1,k) + k) mod n z J(1,k) = 0; dla (100, 7) "
                    "daje 49 w indeksie zerowym, czyli 50 w numeracji od 1. "
                    "Pułapka: liczenie „ręcznie” na kartce myli się przy ~30. osobie.",
             solution="Ocalały: 50")
]


def fill() -> None:
    register(_T)
