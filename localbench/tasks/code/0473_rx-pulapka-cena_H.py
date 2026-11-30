# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-pulapka-cena
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rx-pulapka-cena — Pułapka: przecinek vs kropka

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-pulapka-cena", domain="regex", level=4, lang="pl", title="Pułapka: przecinek vs kropka",
         prompt=("Masz dopasować cenę „1 234,56 zł”. Dlaczego `\\d+,\\d{2}` jest błędne? "
                 "Podaj poprawny wzorzec w ```regex, uwzględniający separator tysięcy (spacja lub kropka)."),
         max_tokens=400,
         evaluator=review_regex("rx-pulapka-cena"),
         expect=r"^(?:\d{1,3}(?:[ .]\d{3})+|\d+),\d{2} zł$")
]


def fill() -> None:
    register(_T)
