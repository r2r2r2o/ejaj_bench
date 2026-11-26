"""rx-slowa-palindrom — Regex: powtórzone słowo

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-slowa-palindrom", domain="regex", difficulty=3, lang="pl", title="Regex: powtórzone słowo",
         prompt=("Napisz regex, który znajdzie **dwa razy to samo słowo pod rząd** (np. „to to”, „the the”) "
                 "z użyciem backreference. Zwróć sam wzorzec w ```regex."),
         max_tokens=300,
         evaluator=review_regex("rx-slowa-palindrom"),
         expect=r"\b(\w+)\s+\1\b")
]


def fill() -> None:
    register(_T)
