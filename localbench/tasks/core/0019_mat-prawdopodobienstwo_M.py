"""mat-prawdopodobienstwo — Prawdopodobieństwo bez zwracania

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="mat-prawdopodobienstwo", domain="matematyka", difficulty=3,
        title="Prawdopodobieństwo bez zwracania",
        prompt=(
            "W pudełku jest 5 kul białych i 3 czarne. Losujemy 2 kule bez zwracania.\n"
            "Jakie jest prawdopodobieństwo, że obie są białe? Podaj ułamek w najprostszej postaci (np. `3/7`)."
        ),
        max_tokens=400,
        evaluator=matches(r"\b(5\s*/\s*14)\b"),
        expect="5/14",
    )
]


def fill() -> None:
    register(_T)
