# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-pesel
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""rx-pesel — Regex: walidacja PESEL

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import rx

_T: list[Task] = [
    Task(key="rx-pesel", domain="regex", level=2, lang="pl", title="Regex: walidacja PESEL",
         prompt=("Napisz wyrażenie regularne dopasowujące **poprawnie sformatowany** PESEL (11 cyfr) "
                 "jako cały string. Zwróć sam wzorzec w ```regex."),
         max_tokens=350,
         evaluator=rx([("44051401359", True), ("12345678901", True), ("1234567890", False),
                       ("123456789012", False), ("4405140135a", False),
                       # karta 211: „jako cały string” — bez spacji przed i po numerze
                       (" 44051401359", False), ("44051401359 ", False)]),
         expect=r"^\d{11}$")
]


def fill() -> None:
    register(_T)
