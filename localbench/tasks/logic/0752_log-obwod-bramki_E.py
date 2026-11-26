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
    Task(key="log-obwod-bramki", domain="logika", difficulty=2, lang="pl",
         title="Logika: bramki i tożsamość Boola",
         prompt=("Czy wyrażenie (A ∧ B) ∨ (A ∧ ¬B) jest równoważne A? Odpowiedz tak/nie i uzasadnij "
                 "w jednym zdaniu prawem rozdzielności."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _bool_identity(t),
         expect="Tak: (A∧B)∨(A∧¬B) = A∧(B∨¬B) = A∧1 = A (prawo rozdzielności).")
]


def fill() -> None:
    register(_T)
