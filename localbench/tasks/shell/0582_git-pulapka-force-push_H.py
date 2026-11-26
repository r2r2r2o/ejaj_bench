"""git-pulapka-force-push — Pułapka: force push na main

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-pulapka-force-push", domain="git", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: force push na main",
         prompt=("Kolega zrobił `git push --force` na `main` i zniknęły commity innych. Jak je odzyskać i jak "
                 "zapobiec temu w przyszłości? Podaj po jednym konkretnym rozwiązaniu na oba punkty."),
         max_tokens=800,
         evaluator=kw([("reflog/origin", ["reflog", "origin/main", "odzysk", "hash"]),
                       ("ochrona brancha", ["protected", "ochrona", "allow force", "force push off", "ruleset", "branch protection"])]),
         expect="Odzyskanie: na klonie, który ma stare commity — `git reflog`/`git log origin/main` i push z "
                "poprawnym hashem (`git push --force-with-lease origin <hash>:main`). Profilaktyka: włącz branch "
                "protection / ruleset blokujący force push do main.")
]


def fill() -> None:
    register(_T)
