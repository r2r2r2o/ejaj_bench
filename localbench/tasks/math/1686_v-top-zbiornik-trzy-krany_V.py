# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-zbiornik-trzy-krany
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
"""v-top-zbiornik-trzy-krany — Matematyka: trzy krany napełniające zbiornik

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-zbiornik-trzy-krany", domain="matematyka", level=5,
             title="Matematyka: trzy krany napełniające zbiornik",
             prompt=(
                 "Pierwszy kran napełnia zbiornik w 6 godzin, drugi w 12 godzin, trzeci w 18 godzin. "
                 "Opróżnianie jest zamknięte. Ile czasu zajmie napełnienie zbiornika przy wszystkich "
                 "trzech kranach otwartych jednocześnie? Podaj w godzinach z dokładnością do dwóch "
                 "miejsc po przecinku. Format: `Czas: <liczba> h`"
             ),
             max_tokens=400,
             evaluator=number_is(3.27, tol=0.02),
             expect="3,27 h (dokładnie 36/11 h ≈ 3 h 16 min 22 s). Sumujemy WYDAJNOŚCI, nie czasy: "
                    "1/6 + 1/12 + 1/18 = 6/36 + 3/36 + 2/36 = 11/36 zbiornika na godzinę, "
                    "więc czas = 36/11 h ≈ 3,2727 h. Pułapka: średnia czasów (12 h) jest błędna.",
             solution="Czas: 3.27 h")
]


def fill() -> None:
    register(_T)
