"""prog-debug-strategia — Strategia debugowania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-debug-strategia", domain="programowanie", difficulty=2, lang="pl",
        title="Strategia debugowania",
        prompt=(
            "Aplikacja produkcyjna zwraca błędne dane tylko u 1% użytkowników i tylko w piątki po 22:00. "
            "Podaj 4 konkretne kroki diagnozy w kolejności, każdy w osobnej linii."
        ),
        max_tokens=450,
        evaluator=any_group([["log"], ["metryk", "monitor", "repro"], ["dane", "warunk", "środowisk", "srodowisk"], ["izol", "hipotez", "bisekcj", "test"]]),
        expect=("1) Przejrzeć logi i metryki z okna 22:00. 2) Spróbować reprodukcji na danych z piątku. "
                "3) Wyizolować zmienną środowiskową. 4) Postawić hipotezę i zweryfikować testem."),
    )
]


def fill() -> None:
    register(_T)
