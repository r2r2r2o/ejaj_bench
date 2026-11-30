# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-pociagi-mucha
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
"""v-top-pociagi-mucha — Matematyka: mucha między dwoma pociągami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-pociagi-mucha", domain="matematyka", level=5,
             title="Matematyka: mucha między dwoma pociągami",
             prompt=(
                 "Dwa pociągi jadą naprzeciw siebie po tym samym torze, dzieli je 300 km. "
                 "Prędkości: 60 km/h i 90 km/h. W chwili startu mucha leci z pierwszego pociągu "
                 "z prędkością 120 km/h w stronę drugiego, zawraca natychmiast i leci w kółko, "
                 "aż pociągi się zderzą. Ile kilometrów przeleci mucha? Format: `Mucha: <liczba> km`"
             ),
             max_tokens=400,
             evaluator=number_is(240),
             expect="240 km. Trik: nie sumujemy nieskończonego szeregu, liczymy CZAS do zderzenia. "
                    "Pociągi zbliżają się z prędkością 150 km/h, więc spotkanie po 300/150 = 2 h. "
                    "Mucha leci 2 h · 120 km/h = 240 km.",
             solution="Mucha: 240 km")
]


def fill() -> None:
    register(_T)
