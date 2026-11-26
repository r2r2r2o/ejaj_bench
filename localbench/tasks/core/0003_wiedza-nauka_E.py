"""wiedza-nauka — Fakty naukowe (chemia + fizyka + biologia)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-nauka", domain="wiedza", difficulty=2,
        title="Fakty naukowe (chemia + fizyka + biologia)",
        prompt=(
            "Odpowiedz na trzy pytania, każde w osobnej linii, bez wyjaśnień:\n"
            "1) Symbol chemiczny potasu?\n"
            "2) Jaka jednostka w układzie SI opisuje moc?\n"
            "3) Ile komór ma dorosły człowiek — odpowiedz rzędem wielkości (np. 'milion', 'bilion')?"
        ),
        max_tokens=200,
        evaluator=any_group([["k"], ["wat", "watt"], ["bilion", "trylion", "10^13", "10^14", "biliard"]]),
        expect="K / wat / bilion (rzędu 10^13)",
    )
]


def fill() -> None:
    register(_T)
