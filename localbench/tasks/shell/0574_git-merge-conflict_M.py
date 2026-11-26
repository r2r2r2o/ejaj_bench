"""git-merge-conflict — Git: rozwiązywanie konfliktu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_required_actions, kw

_T: list[Task] = [
    Task(key="git-merge-conflict", domain="git", difficulty=3, lang="pl", title="Git: rozwiązywanie konfliktu",
         prompt=("Opisz w 4 krokach procedurę rozwiązania konfliktu merge w pliku `a.txt`: jak znaleźć pliki "
                 "w konflikcie, jak oznaczyć rozwiązanie, jak dokończyć merge i jak przerwać, by wrócić do "
                 "stanu sprzed. Polecenia w ```bash."),
         max_tokens=1150,
         evaluator=git_required_actions(kw([("status/diff", ["git status", "git diff", "--name-only", "unmerged"]),
                       ("edycja markerów", ["<<<<<<<", ">>>>>>>", "edyt", "marker", "rozwiąż", "rozwiaz"]),
                       ("add+commit", ["git add", "git commit", "git merge --continue"]),
                       ("abort", ["merge --abort", "abort"])]), "merge"),
         expect="git status/diff --name-only → edycja markerów <<<<<<< ======= >>>>>>> → git add a.txt && "
                "git commit (lub git merge --continue) → w razie problemu git merge --abort.")
]


def fill() -> None:
    register(_T)
