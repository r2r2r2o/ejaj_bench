"""pl-falszywy-przyjaciel — Pułapki tłumaczeniowe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-falszywy-przyjaciel", domain="polski", difficulty=2,
        title="Pułapki tłumaczeniowe",
        prompt=(
            "Co znaczy angielskie słowo `eventually`? Odpowiedz po polsku, jednym słowem lub krótkim zwrotem. "
            "Uwaga: to nie jest 'ewentualnie'."
        ),
        max_tokens=200,
        evaluator=any_group([["ostatecznie", "w końcu", "w koncu", "finalnie", "wreszcie", "z czasem", "w końcowym"]]),
        expect="ostatecznie / w końcu",
    )
]


def fill() -> None:
    register(_T)
