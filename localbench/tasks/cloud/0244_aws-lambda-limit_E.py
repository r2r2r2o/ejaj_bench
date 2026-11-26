"""aws-lambda-limit — Lambda: limit czasu (timeout)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="aws-lambda-limit", domain="aws", difficulty=2, lang="pl",
        title="Lambda: limit czasu (timeout)",
        prompt=(
            "Funkcja API Gateway -> Lambda ma domyślny timeout 3 s, przetwarza zapytanie w 12 s. "
            "Podaj dwa poprawne rozwiązania architektoniczne (nie 'podnieś timeout') i wskaż to, "
            "które jest właściwe dla synchronicznego API."
        ),
        max_tokens=400,
        evaluator=any_group([["kolejk", "sqs", "eventbridge"], ["asynchroniczn", "webhook", "polling", "paginacj"], ["ses", "nie dotyczy", "nie nadaje", "synchronicz"]]),
        expect="asynchronicznie przez SQS + polling/webhook; synchroniczne API nie powinno trwać 12 s",
    )
]


def fill() -> None:
    register(_T)
