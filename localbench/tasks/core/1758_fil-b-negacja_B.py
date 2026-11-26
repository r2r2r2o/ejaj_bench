"""fil-b-negacja — Logika: podwójna negacja

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="fil-b-negacja", domain="filozofia", difficulty=1,
             title="Logika: podwójna negacja",
             prompt=(
                 "Zdanie: „Nieprawdą jest, że nie pada”. Podaj, czy wynika z tego, "
                 "że pada. Odpowiedz TAK lub NIE."
             ),
             max_tokens=200,
             evaluator=lambda text, _r="": (1.0, "TAK") if re.match(r"^\s*(?:```[a-z]*\s*)?tak\b", text or "", re.I) else (0.0, "oczekiwano TAK"),
             solution="TAK, pada — podwójna negacja znosi się: ¬¬p ≡ p, więc pada.",
             expect="Podwójna negacja znosi się: ¬¬p ≡ p. Odpowiedź: TAK, pada.")
]


def fill() -> None:
    register(_T)
