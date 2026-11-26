"""logo-analiza-obrotu — Logo: ile obrotów i kątów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _turn_analysis(text: str) -> tuple[float, str]:
    from localbench.util import numbers

    found = numbers(text or "")
    reps = any(abs(v - 12) < 1e-9 for v in found)
    angle = any(abs(v - 360) < 1e-9 for v in found)
    score = 0.5 * reps + 0.5 * angle
    return round(score, 2), f"powtórzenia=12 {'ok' if reps else 'NIE'} | kąt=360 {'ok' if angle else 'NIE'}"

_T: list[Task] = [
    Task(key="logo-analiza-obrotu", domain="logo", difficulty=2, lang="pl",
         title="Logo: ile obrotów i kątów",
         prompt=("Ile razy wykona się ciało pętli `repeat 12 [ fd 10 rt 30 ]` i o jaki kąt łącznie obróci "
                 "się żółw? Format: `Powtórzenia: X, Kąt: Y°`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _turn_analysis(t),
         expect="Powtórzenia: 12, Kąt: 360° (12 · 30).")
]


def fill() -> None:
    register(_T)
