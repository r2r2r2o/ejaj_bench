"""git-remote-fetch — Git: praca z remote

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-remote-fetch", domain="git", difficulty=2, lang="pl", title="Git: praca z remote",
         prompt=("Czym różni się `git fetch` od `git pull`? Jak sprawdzić, co jest w origin/main, czego nie ma "
                 "lokalnie? Podaj dwa polecenia w ```bash i jedno zdanie wyjaśnienia."),
         max_tokens=800,
         evaluator=kw([("fetch", ["git fetch"]), ("pull", ["pull", "fetch + merge", "fetch i merge", "rebase"]),
                       ("porównanie", ["git log", "origin/main", "..head", "diff"])]),
         expect="`git fetch` pobiera obiekty i aktualizuje origin/main, nie zmieniając HEAD; `git pull` = fetch + merge "
                "(lub rebase). Podgląd: `git fetch && git log --oneline HEAD..origin/main` (albo `git diff HEAD origin/main`).")
]


def fill() -> None:
    register(_T)
