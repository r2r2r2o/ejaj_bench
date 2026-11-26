"""prog-http — HTTP: kody i semantyka

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-http", domain="programowanie", difficulty=2, lang="pl",
        title="HTTP: kody i semantyka",
        prompt=(
            "Do czego służą kody HTTP: 301, 401, 403, 429? Podaj po jednym zdaniu + przykładzie użycia.\n"
            "Format: cztery linie `KOD: wyjaśnienie`."
        ),
        max_tokens=600,
        evaluator=any_group([["301"], ["401"], ["403"], ["429"]]),
        expect="301: trwałe przekierowanie, 401: brak uwierzytelnienia, 403: brak uprawnień, 429: rate limit.",
    )
]


def fill() -> None:
    register(_T)
