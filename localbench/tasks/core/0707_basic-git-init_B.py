"""basic-git-init — Git: inicjalizacja (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_required_actions, kw

_T: list[Task] = [
    Task(key="basic-git-init", domain="git", difficulty=1, lang="pl", title="Git: inicjalizacja (banalne)",
         prompt=("Podaj trzy polecenia: inicjalizacja repozytorium, dodanie wszystkich plików, pierwszy commit "
                 "z komunikatem `init`. W ```bash."),
         max_tokens=200, evaluator=git_required_actions(kw([("init", ["git init"]), ("add", ["git add"]), ("commit", ["git commit"])]), "init"),
         expect="git init; git add .; git commit -m init")
]


def fill() -> None:
    register(_T)
