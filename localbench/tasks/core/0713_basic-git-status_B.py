"""basic-git-status — Git: status (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-git-status", domain="git", difficulty=1, lang="pl", title="Git: status (banalne)",
         prompt="Czym różni się `git status` od `git log --oneline`? Jedno zdanie dla każdego.",
         max_tokens=200, evaluator=kw([("status", ["stan", "zmian", "robocz", "niezacommit", "staged"]),
                                        ("log", ["histori", "commit", "commity"])]),
         expect="`git status` pokazuje stan katalogu roboczego i indeksu (co zmienione/niezacommitowane); "
                "`git log --oneline` to historia commitów w skróconej formie.")
]


def fill() -> None:
    register(_T)
