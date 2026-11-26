"""aws-cost-s3 — Koszty: klasa storage S3

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="aws-cost-s3", domain="aws", difficulty=3, lang="pl",
        title="Koszty: klasa storage S3",
        prompt=(
            "Masz 10 TB danych archiwalnych, dostępnych średnio raz w roku, przechowywanych 5 lat. "
            "Która klasa S3 jest najtańsza i jaki mechanizm trzeba skonfigurować, aby uniknąć opłat za "
            "wczesne usunięcie? Odpowiedz jednym lub dwoma zdaniami."
        ),
        max_tokens=350,
        evaluator=any_group([["glacier deep", "deep archive"], ["lifecycle", "cykl", "polityk"], ["minimaln", "90", "180", "wczesn", "retention"]]),
        expect="S3 Glacier Deep Archive + lifecycle policy świadoma minimalnego okresu przechowywania",
    )
]


def fill() -> None:
    register(_T)
