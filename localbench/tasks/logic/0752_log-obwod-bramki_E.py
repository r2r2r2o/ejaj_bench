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

from localbench.tasks import Task, register
import re

def _bool_identity(text: str) -> tuple[float, str]:
    """Ocena tożsamości Boola: musi paść 'tak' (jako słowo), prawo i uzasadnienie."""
    body = text or ""
    low = body.lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    if re.search(r"^\s*nie\b", low):
        return 0.0, "błędna odpowiedź: wyrażenie jest równoważne A"
    yes = re.search(r"\btak\b", low) is not None
    law = any(w in low for w in ("rozdzieln", "wyłącz", "wylacz", "b ∨ ¬b", "b or not b", "b lub nie b",
                                 "tożsamoś", "tozsamos", "prawa bool", "algebra bool"))
    why = any(w in low for w in ("tautolog", "zawsze prawd", "zawsze true", "= a", "≡ a", "równoważ", "rownowaz"))
    score = 0.34 * yes + 0.33 * law + 0.33 * why
    return round(score, 2), f"tak={'ok' if yes else 'NIE'} | prawo={'ok' if law else 'NIE'} | uzasadnienie={'ok' if why else 'NIE'}"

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
