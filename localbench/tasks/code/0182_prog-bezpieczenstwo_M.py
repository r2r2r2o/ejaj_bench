"""prog-bezpieczenstwo — Bezpieczeństwo aplikacji

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-bezpieczenstwo", domain="programowanie", difficulty=3, lang="pl",
        title="Bezpieczeństwo aplikacji",
        prompt=(
            "Podaj, jak zapobiegać: (1) SQL injection, (2) XSS w aplikacji webowej, (3) przechowywaniu haseł. "
            "Po jednym konkretnym sposobie dla każdego, maksymalnie 3 zdania."
        ),
        max_tokens=400,
        evaluator=any_group([["parametr", "prepared"], ["escap", "sanitiz", "csp", "encode"], ["bcrypt", "argon", "hash", "scrypt"]]),
        expect="parametryzacja / escapowanie+CSP / bcrypt+hash",
    )
]


def fill() -> None:
    register(_T)
