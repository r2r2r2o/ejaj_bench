"""git-revert-reset — Git: cofanie zmian

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-revert-reset", domain="git", difficulty=3, lang="pl", title="Git: cofanie zmian",
         prompt=("Czym różni się `git revert <hash>` od `git reset --hard <hash>`? Który jest bezpieczny na "
                 "wspólnym branchu i dlaczego? Maksymalnie 3 zdania."),
         max_tokens=400,
         evaluator=kw([("revert nowy commit", ["nowy commit", "odwrotn", "odwraca", "cofa efekt", "nowego commita"]),
                       ("reset przepisuje", ["przepisuj", "usuwa historię", "usuwa historie", "przesuwa", "przestawia"]),
                       ("bezpieczeństwo", ["wspóln", "wspoln", "remote", "push -f", "force", "bezpieczn"])]),
         expect="`revert` tworzy nowy commit odwracający zmiany (historia zostaje, bezpieczny na współdzielonym "
                "branchu). `reset --hard` przesuwa wskaźnik i kasuje zmiany z historii/roboczej — wymaga push -f "
                "i psuje pracę innych.")
]


def fill() -> None:
    register(_T)
