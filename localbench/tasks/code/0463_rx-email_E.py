# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-email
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""rx-email — Regex: uproszczona walidacja e-maila

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-email", domain="regex", level=2, lang="pl", title="Regex: uproszczona walidacja e-maila",
         prompt=("Napisz regex dla e-maili w formacie `nazwa@domena.tld` (litery, cyfry, kropka, minus w nazwie; "
                 "TLD 2-6 liter). Nie musi być RFC 5322. Zwróć sam wzorzec w ```regex."),
         max_tokens=400,
         evaluator=review_regex("rx-email"),
         expect=r"^[A-Za-z0-9.-]+@[\w-]+\.[A-Za-z]{2,6}$")
]


def fill() -> None:
    register(_T)
