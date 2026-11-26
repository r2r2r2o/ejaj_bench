"""rx-datetime — Regex: data ISO + godzina

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-datetime", domain="regex", difficulty=2, lang="pl", title="Regex: data ISO + godzina",
         prompt=("Napisz regex dopasowujący `RRRR-MM-DD HH:MM` (dokładnie ten format, 24h). "
                 "Zwróć sam wzorzec w ```regex."),
         max_tokens=450,
         evaluator=review_regex("rx-datetime"),
         expect=r"^\d{4}-\d{2}-\d{2} (?:[01]\d|2[0-3]):[0-5]\d$")
]


def fill() -> None:
    register(_T)
