"""pl-poprawnosc — Korekta błędów językowych

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-poprawnosc", domain="polski", difficulty=1,
        title="Korekta błędów językowych",
        prompt="Popraw zdanie, zachowując znaczenie: `Wczoraj poszłem do sklepu i kupiłem pięc jabłek.`\nPodaj tylko poprawione zdanie.",
        max_tokens=200,
        evaluator=any_group([["poszedłem", "poszłam", "poszliśmy"], ["pięć", "piec", "5"]]),
        expect="Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.",
    )
]


def fill() -> None:
    register(_T)
