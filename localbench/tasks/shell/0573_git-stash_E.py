"""git-stash — Git: stash

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_required_actions, kw

_T: list[Task] = [
    Task(key="git-stash", domain="git", difficulty=2, lang="pl", title="Git: stash",
         prompt=("Masz niezacommitowane zmiany, ale musisz szybko przełączyć branch. Napisz polecenia: schowanie "
                 "zmian, przełączenie na `hotfix`, powrót i przywrócenie zmian (łącznie z nieśledzonymi plikami).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=800,
         evaluator=git_required_actions(kw([("stash -u", ["stash", "-u", "--include-untracked", "untracked"]),
                       ("checkout", ["checkout", "switch"]), ("pop/apply", ["pop", "apply"])]), "stash"),
         expect="git stash push -u -m 'wip'; git switch hotfix; ...; git switch -; git stash pop")
]


def fill() -> None:
    register(_T)
