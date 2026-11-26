"""prog-async — Współbieżność: async vs wątki

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-async", domain="programowanie", difficulty=3, lang="pl",
        title="Współbieżność: async vs wątki",
        prompt=(
            "Czym różni się model async/await od wątków? W jakim przypadku async jest lepszy, a kiedy gorszy? "
            "Maksymalnie 4 zdania, konkretnie."
        ),
        max_tokens=350,
        evaluator=any_group([["i/o", "sieci", "dysk", "blokuj", "blokując"], ["goryl", "cpu", "oblicze", "wątk", "watk", "proces"]]),
        expect="async dla I/O, wątki/procesy dla CPU-bound",
    )
]


def fill() -> None:
    register(_T)
