# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-obwod-bramki
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""log-obwod-bramki — Logika: bramki i tożsamość Boola

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


def _bool_identity(text: str) -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold().rstrip('.!?')
    body = re.sub(r'^tak\.\s+', 'tak, ', body)
    yes = re.match(r'tak\b', body) and not re.search(r'[.!?]|\bnie\s+(?:jest|daje|wynika)\b', body)
    law = re.search(r'\brozdzieln\w*|\bwylacz\w*\s+a\s+przed\s+nawias', body)
    disjunction = r'\(\s*(?:b\s*∨\s*¬\s*b|¬\s*b\s*∨\s*b)\s*\)'
    product = rf'(?:\ba\s*∧\s*{disjunction}|{disjunction}\s*∧\s*a\b)'
    factored = re.search(product, body)
    original = r'\(\s*a\s*∧\s*b\s*\)\s*∨\s*\(\s*a\s*∧\s*¬\s*b\s*\)'
    applied_law = re.search(rf'{original}\s*[=≡]\s*{product}', body)
    identity = re.search(r'(?:\ba\s*∧\s*1|\b1\s*∧\s*a)\s*[=≡]\s*a\b|\btautologi\w*|zawsze prawdziw', body)
    correct = bool(yes and (law or applied_law) and factored and identity)
    return (1.0 if correct else 0.5 if yes else 0.0), (
        'wymagane: tak, rozdzielność i prawdziwa alternatywa w jednym zdaniu'
    )

_T: list[Task] = [
    Task(key="log-obwod-bramki", domain="logika", level=2, lang="pl",
         title="Logika: bramki i tożsamość Boola",
         prompt=("Czy wyrażenie (A ∧ B) ∨ (A ∧ ¬B) jest równoważne A? Odpowiedz tak/nie i uzasadnij "
                 "w jednym zdaniu prawem rozdzielności."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _bool_identity(t),
         expect="Tak: (A∧B)∨(A∧¬B) = A∧(B∨¬B) = A∧1 = A (prawo rozdzielności).")
]


def fill() -> None:
    register(_T)
