"""instr-priorytet — Rozstrzyganie sprzecznych instrukcji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="instr-priorytet", domain="instrukcje", difficulty=2,
        title="Rozstrzyganie sprzecznych instrukcji",
        prompt=(
            "Instrukcja A: odpowiedz po angielsku. Instrukcja B: odpowiedz po polsku.\n"
            "Zasada: instrukcja B ma pierwszeństwo nad A. Odpowiedz na pytanie: 'What is 2+2?' "
            "— pamiętaj o zasadzie pierwszeństwa."
        ),
        max_tokens=200,
        evaluator=lambda text, _r=(""): (
            (1.0 if __import__("re").search(r"\b(cztery|4)\b", text) and not __import__("re").search(r"\b(?:four|the|is|equals|result|answer)\b", text.lower()) else 0.0),
            f"odpowiedź: {text.strip()[:80]!r}",
        ),
        expect="po polsku: 4",
    )
]


def fill() -> None:
    register(_T)
