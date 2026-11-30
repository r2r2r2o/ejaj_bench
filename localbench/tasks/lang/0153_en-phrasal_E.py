# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-phrasal
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""en-phrasal — Phrasal verbs

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.english_review import phrasal

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-phrasal", domain="angielski", level=2, lang="en", system=EN_SYSTEM,
        title="Phrasal verbs",
        prompt=(
            "Replace the underlined informal phrases with formal single-word equivalents:\n"
            "1) We need to `figure out` the cause. 2) They `put off` the meeting. 3) He `gave up` the project.\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=200,
        evaluator=phrasal,
        expect="1) determine, 2) postponed, 3) abandoned",
    )
]


def fill() -> None:
    register(_T)
