# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-regex-kropka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""basic-regex-kropka — Regex: co robi kropka

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-regex-kropka", domain="regex", level=1, lang="pl", title="Regex: co robi kropka",
         prompt="Co dopasowuje `.` w regexie i jak dopasować literalną kropkę? Jedno zdanie dla każdego.",
         max_tokens=200, evaluator=kw([("dowolny znak", ["dowoln", "any", "jeden znak", "znak (z wyjątkiem", "poza nowa"]),
                                        ("escape", ["\\.", "escape", "backslash", "\\."])]),
         expect="`.` dopasowuje dowolny znak poza nową linią; literalną kropkę zapisujemy `\\.`.")
]


def fill() -> None:
    register(_T)
