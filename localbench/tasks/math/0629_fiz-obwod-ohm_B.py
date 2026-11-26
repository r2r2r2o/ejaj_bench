"""fiz-obwod-ohm — Fizyka: prawo Ohma

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _ohm(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    has_i = bool(_re.search(r"\bi\s*=\s*3\b|\b3\s*a\b|\b3\s*amper", body))
    has_p = bool(_re.search(r"\bp\s*=\s*36\b|\b36\s*w\b|\b36\s*wat", body))
    if has_i and has_p:
        return 1.0, "I=3 A, P=36 W"
    if has_i or has_p:
        return 0.4, f"częściowo: I={has_i}, P={has_p}"
    return 0.0, f"brak I=3 A i P=36 W: {body[:60]!r}"

_T: list[Task] = [
    Task(key="fiz-obwod-ohm", domain="fizyka", difficulty=1, lang="pl", title="Fizyka: prawo Ohma",
         prompt=("Napięcie 12 V na oporniku 4 Ω. Podaj prąd i moc wydzielaną na oporniku. "
                 "Format: `I = <liczba> A, P = <liczba> W`."),
         max_tokens=700,
         evaluator=lambda t, _=(""): _ohm(t),
         expect="I = 3 A, P = 36 W (U²/R).")
]


def fill() -> None:
    register(_T)
