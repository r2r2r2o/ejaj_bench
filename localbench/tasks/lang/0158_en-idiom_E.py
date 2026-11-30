# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-idiom
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""en-idiom — Idiom comprehension

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.english_review import idiom

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-idiom", domain="angielski", level=2, lang="en", system=EN_SYSTEM,
        title="Idiom comprehension",
        prompt=(
            "Explain what `to bite the bullet` means in one sentence and use it in a work-related example."
        ),
        max_tokens=250,
        evaluator=idiom,
        expect="To bite the bullet means to face an unpleasant task. At work, our team bit the bullet and told the client about the delay.",
    )
]


def fill() -> None:
    register(_T)
