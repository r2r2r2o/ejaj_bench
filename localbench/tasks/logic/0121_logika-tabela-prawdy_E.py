"""logika-tabela-prawdy — Tabela prawdy i tautologia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_tautology(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    yes = "tak" in body[:40]
    reason = any(k in body for k in ("implikacj", "nie może", "zawsze", "prawdziw", "wynika"))
    score = 0.6 * yes + 0.4 * reason
    return score, f"tak={yes}, uzasadnienie={reason}"

_T: list[Task] = [
    Task(
        key="logika-tabela-prawdy", domain="logika", difficulty=2,
        title="Tabela prawdy i tautologia",
        prompt=(
            "Zbadaj formułę: (p ∧ q) → p. Czy jest tautologią? Odpowiedz `Tautologia: tak/nie` "
            "i w jednym zdaniu uzasadnij."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_tautology(text),
        expect="Tautologia: tak, ponieważ jeśli p i q są prawdziwe, to p jest prawdziwe, więc implikacja zawsze daje prawdę.",
    )
]


def fill() -> None:
    register(_T)
