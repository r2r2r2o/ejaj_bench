"""en-reading — Reading comprehension (inference)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T: list[Task] = [
    Task(
        key="en-reading", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Reading comprehension (inference)",
        prompt=(
            "Read the paragraph and answer.\n\n"
            "\"The team had shipped the feature on Friday. By Monday morning, support tickets had tripled, "
            "and the on-call engineer found that the new caching layer returned stale data whenever the "
            "cluster failed over. The rollback took eleven minutes.\"\n\n"
            "Question: What was the ROOT CAUSE of the incident? Answer in one short sentence."
        ),
        max_tokens=250,
        evaluator=any_group([["stale", "cache", "cach"]]),
        expect="stale data from the new caching layer during failover",
    )
]


def fill() -> None:
    register(_T)
