"""rx-email — Regex: uproszczona walidacja e-maila

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-email", domain="regex", difficulty=2, lang="pl", title="Regex: uproszczona walidacja e-maila",
         prompt=("Napisz regex dla e-maili w formacie `nazwa@domena.tld` (litery, cyfry, kropka, minus w nazwie; "
                 "TLD 2-6 liter). Nie musi być RFC 5322. Zwróć sam wzorzec w ```regex."),
         max_tokens=400,
         evaluator=review_regex("rx-email"),
         expect=r"^[A-Za-z0-9.-]+@[\w-]+\.[A-Za-z]{2,6}$")
]


def fill() -> None:
    register(_T)
