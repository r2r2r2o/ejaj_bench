# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-slowa-palindrom
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""rx-slowa-palindrom — Regex: powtórzone słowo

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-slowa-palindrom", domain="regex", level=3, lang="pl", title="Regex: powtórzone słowo",
         prompt=("Napisz regex, który znajdzie **dwa razy to samo słowo pod rząd** (np. „to to”, „the the”) "
                 "z użyciem backreference. Zwróć sam wzorzec w ```regex."),
         max_tokens=300,
         evaluator=review_regex("rx-slowa-palindrom"),
         expect=r"\b(\w+)\s+\1\b")
]


def fill() -> None:
    register(_T)
