"""prog-baza-danych — Bazy danych: N+1 i transakcje

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-baza-danych", domain="programowanie", difficulty=3, lang="pl",
        title="Bazy danych: N+1 i transakcje",
        prompt=(
            "Wyjaśnij: (1) problem N+1 zapytań i jak go rozwiązać, (2) czym są poziomy izolacji transakcji "
            "i dlaczego READ COMMITTED wciąż dopuszcza anomalie. Maksymalnie 5 zdań."
        ),
        max_tokens=450,
        evaluator=any_group([["n+1", "n + 1"], ["join", "eager", "batch", "prefetch", "include"], ["izolacj"], ["niepowtarzaln", "phantom", "read committed", "anomali"]]),
        expect="N+1 → join/eager; izolacje; phantom/dirty read",
    )
]


def fill() -> None:
    register(_T)
