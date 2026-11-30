# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-zarowka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""v-top-zarowka — Logika: żarówka i dzielniki (ekstremalne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-zarowka", domain="logika", level=5,
             title="Logika: żarówka i dzielniki (ekstremalne)",
             prompt=(
                 "W korytarzu jest 100 żarówek, wszystkie zgaszone. Przechodzi 100 osób: "
                 "osoba k zmienia stan każdej żarówki, której numer jest podzielny przez k. "
                 "Ile żarówek świeci się na końcu?"
             ),
             max_tokens=700,
             evaluator=number_is(10),
             expect="10. Żarówka n zmienia stan tyle razy, ile ma dzielników. Świeci się, gdy "
                    "liczba dzielników jest nieparzysta — a to zachodzi tylko dla KWADRATÓW: "
                    "1, 4, 9, 16, 25, 36, 49, 64, 81, 100.",
             solution="Świeci: 10")
]


def fill() -> None:
    register(_T)
