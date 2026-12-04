# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-reading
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
"""en-reading — Reading comprehension (inference)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.cross_shard_review import english_cache

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."
_REFERENCE = "The new caching layer returned stale data during failover."

_T: list[Task] = [
    Task(
        key="en-reading", domain="angielski", level=2, lang="en", system=EN_SYSTEM,
        title="Reading comprehension (inference)",
        prompt=(
            "Read the paragraph and answer.\n\n"
            "\"The team had shipped the feature on Friday. By Monday morning, support tickets had tripled, "
            "and the on-call engineer found that the new caching layer returned stale data whenever the "
            "cluster failed over. The rollback took eleven minutes.\"\n\n"
            "Question: What was the ROOT CAUSE of the incident? Answer in one short sentence."
        ),
        max_tokens=250,
        evaluator=english_cache,
        expect=_REFERENCE,
        solution=_REFERENCE,
    )
]


def fill() -> None:
    register(_T)
