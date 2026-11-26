"""prog-git — Git: praktyczne scenariusze

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-git", domain="programowanie", difficulty=2, lang="pl",
        title="Git: praktyczne scenariusze",
        prompt=(
            "Odpowiedz krótko, komendami:\n"
            "1) Jak cofnąć OSTATNI commit, zachowując zmiany w plikach?\n"
            "2) Jak przenieść 3 ostatnie commity na inną gałąź?\n"
            "3) Jak sprawdzić, kto ostatnio zmienił konkretną linię pliku?"
        ),
        max_tokens=400,
        evaluator=any_group([["reset --soft", "reset soft"], ["cherry-pick", "rebase", "reset --hard", "branch"], ["blame"]]),
        expect="git reset --soft HEAD~1 / cherry-pick lub rebase / git blame",
    )
]


def fill() -> None:
    register(_T)
