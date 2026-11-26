"""rx-ipv4 — Regex: adres IPv4

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-ipv4", domain="regex", difficulty=3, lang="pl", title="Regex: adres IPv4",
         prompt=("Napisz regex dopasowujący poprawny adres IPv4 (każdy oktet 0-255). "
                 "Nie musi odrzucać wiodących zer w oktetach, ale musi odrzucać 256+. "
                 "Zwróć sam wzorzec w ```regex."),
         max_tokens=350,
         evaluator=review_regex("rx-ipv4"),
         expect=r"^((25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)$")
]


def fill() -> None:
    register(_T)
