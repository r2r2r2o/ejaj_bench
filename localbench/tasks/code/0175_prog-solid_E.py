"""prog-solid — Zasady SOLID

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-solid", domain="programowanie", difficulty=2, lang="pl",
        title="Zasady SOLID",
        prompt=(
            "Wyjaśnij jednym zdaniem każdą z zasad SOLID, każda w nowej linii, z literą: S, O, L, I, D."
        ),
        max_tokens=400,
        evaluator=any_group([
            ["odpowiedzialno"],
            ["otwart", "rozszerzan", "zamknięt", "zamkniet"],
            ["liskov", "podtyp", "zastąpi"],
            ["interfejs", "interfejsów", "wąsk", "was"],
            ["odwrócenie zależności", "odwrocenie zaleznosci", "abstrakcj", "zależności"],
        ]),
        expect=("S: jedna odpowiedzialność. O: otwarta na rozszerzenia. L: Liskov – podtyp zastępuje bazę. "
                "I: interfejsy wąskie. D: odwrócenie zależności."),
    )
]


def fill() -> None:
    register(_T)
