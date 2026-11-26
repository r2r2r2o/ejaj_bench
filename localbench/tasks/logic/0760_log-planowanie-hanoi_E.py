"""log-planowanie-hanoi — Logika: wieża Hanoi — liczba ruchów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _hanoi(text: str) -> tuple[float, str]:
    body = text or ""
    pairs = {(int(a), int(b)) for a, b in re.findall(r"(?<!\d)([34])\s*[:→=]\s*(\d+)(?!\d|\s*\^)", body)}
    has7, has15 = (3, 7) in pairs, (4, 15) in pairs
    return (0.5 * has7 + 0.5 * has15), f"3->7 {'ok' if has7 else 'NIE'} | 4->15 {'ok' if has15 else 'NIE'}"

_T: list[Task] = [
    Task(key="log-planowanie-hanoi", domain="logika", difficulty=2, lang="pl",
         title="Logika: wieża Hanoi — liczba ruchów",
         prompt=("Ile minimalnie ruchów trzeba, aby przełożyć wieżę Hanoi z 3 krążkami? A dla 4 krążków? "
                 "Format: `3: X, 4: Y`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _hanoi(t),
         expect="3: 7, 4: 15 — wzór 2ⁿ − 1.")
]


def fill() -> None:
    register(_T)
