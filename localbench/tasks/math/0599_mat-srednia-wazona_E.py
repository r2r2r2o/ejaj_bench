"""mat-srednia-wazona — Matematyka: średnia ważona

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _weighted(text: str) -> tuple[float, str]:
    body = text or ""
    m = re.search(r"(?:średnia|srednia)\s*[:=]\s*([+-]?\d+(?:[.,]\d+)?)", body, re.I)
    if not m:
        m = re.search(r"(?<![\d.,])([+-]?\d+(?:[.,]\d+)?)", body)
    value = float(m.group(1).replace(",", ".")) if m else None
    return (1.0, "4,30") if value == 4.3 else (0.0, "oczekiwano 4,30")

_T: list[Task] = [
    Task(key="mat-srednia-wazona", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: średnia ważona",
         prompt=("Oceny 3, 4, 5 z wagami 2, 3, 5. Ile wynosi średnia ważona? Podaj z dokładnością do dwóch miejsc "
                 "po przecinku. Format: `Średnia: X`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _weighted(t),
         expect="Średnia: 4,30 ((3·2 + 4·3 + 5·5) / 10 = 43/10).")
]


def fill() -> None:
    register(_T)
