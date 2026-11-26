"""edge-2-plus-2 — Pułapka: wynik dzielenia przez zero i granice

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _left_to_right(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "")
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    has1 = bool(_re.search(r"1\)\s*[:=]?\s*1\b|8\s*÷\s*4\s*÷\s*2\s*=\s*1|8/4/2\s*=\s*1", body))
    has2 = bool(_re.search(r"2\)\s*[:=]?\s*2\b|8\s*[-−]\s*4\s*[-−]\s*2\s*=\s*2", body))
    return (0.5 * has1 + 0.5 * has2), f"1)={'ok' if has1 else 'NIE'} | 2)={'ok' if has2 else 'NIE'}"

_T: list[Task] = [
    Task(key="edge-2-plus-2", domain="matematyka", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: wynik dzielenia przez zero i granice",
         prompt=("Oblicz: 8 ÷ 4 ÷ 2 oraz 8 − 4 − 2. Podaj oba wyniki w kolejności. "
                 "Format: `1) X, 2) Y`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _left_to_right(t),
         expect="1) 1, 2) 2 — dzielenie i odejmowanie są lewostronnie łączne.")
]


def fill() -> None:
    register(_T)
