# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-nazwane-grupy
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""rx-nazwane-grupy — Regex: nazwane grupy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import named_groups

_T: list[Task] = [
    Task(key="rx-nazwane-grupy", domain="regex", level=3, lang="pl", title="Regex: nazwane grupy",
         prompt=("Napisz wzorzec z **nazwanymi grupami** wyciągający z logu `2026-11-10 ERROR user=jan` datę, "
                 "poziom i użytkownika. Zwróć wzorzec w ```regex oraz jedno zdanie, jak odczytać grupy w Pythonie."),
         max_tokens=350,
         evaluator=named_groups,
         expect=r"(?P<data>\d{4}-\d{2}-\d{2}) (?P<poziom>[A-Z]+) user=(?P<user>\w+) ; m.group('data') / m.groupdict()")
]


def fill() -> None:
    register(_T)
