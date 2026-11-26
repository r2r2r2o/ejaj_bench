"""git-worktree — Git: worktree i submoduły

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-worktree", domain="git", difficulty=3, lang="pl", title="Git: worktree i submoduły",
         prompt=("Jak pracować równolegle na dwóch branchach bez klonowania repozytorium? Podaj polecenie `git worktree` "
                 "oraz jedno ograniczenie (czego nie można zrobić na tym samym branchu)."),
         max_tokens=550,
         evaluator=kw([("worktree add", ["git worktree add"]), ("branch", ["branch", "-b", "gałą", "gałę", "gala", "gale"]),
                       ("ograniczenie", ["ten sam branch", "tego samego branchu", "tej samej gałęzi", "tej samej galezi",
                                        "jednocześ", "jednoczes", "zajęt", "zajet", "jeden branch"])]),
         expect="git worktree add ../hotfix hotfix — osobny katalog roboczy dla brancha. Ograniczenie: nie można "
                "mieć tego samego brancha check-outowanego w dwóch worktree jednocześnie.")
]


def fill() -> None:
    register(_T)
