"""git-tag — Git: tagowanie wydania

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_required_actions, kw

_T: list[Task] = [
    Task(key="git-tag", domain="git", difficulty=1, lang="pl", title="Git: tagowanie wydania",
         prompt=("Utwórz tag adnotowany `v1.0.0` z opisem `Release 1.0.0` i wypchnij go do origin. Podaj oba "
                 "polecenia w ```bash i wyjaśnij różnicę między tagiem lekkim a adnotowanym (1 zdanie)."),
         max_tokens=400,
         evaluator=git_required_actions(kw([("tag -a", ["tag -a", "tag  -a", "-a v1.0.0", "git tag -a"]), ("message", ["-m"]),
                       ("push tag", ["push origin", "push --tags"])]), "tag"),
         expect="git tag -a v1.0.0 -m 'Release 1.0.0'; git push origin v1.0.0. Tag adnotowany ma autora, datę i "
                "wiadomość (obiekt), lekki to tylko wskaźnik na commit.")
]


def fill() -> None:
    register(_T)
