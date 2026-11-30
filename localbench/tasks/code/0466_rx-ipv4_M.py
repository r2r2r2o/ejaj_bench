# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-ipv4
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
"""rx-ipv4 — Regex: adres IPv4

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-ipv4", domain="regex", level=3, lang="pl", title="Regex: adres IPv4",
         prompt=("Napisz regex dopasowujący poprawny adres IPv4 (każdy oktet 0-255). "
                 "Nie musi odrzucać wiodących zer w oktetach, ale musi odrzucać 256+. "
                 "Zwróć sam wzorzec w ```regex."),
         max_tokens=350,
         evaluator=review_regex("rx-ipv4"),
         expect=r"^((25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)$")
]


def fill() -> None:
    register(_T)
