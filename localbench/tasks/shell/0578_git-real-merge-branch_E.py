"""git-real-merge-branch — Git: praca na branchu (realny test)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

_T: list[Task] = [
    Task(key="git-real-merge-branch", domain="git", difficulty=2, lang="pl", title="Git: praca na branchu (realny test)",
         prompt=("Napisz polecenia: utwórz branch `feature`, przełącz się na niego, dodaj plik `f.txt` z treścią "
                 "`x`, zacommituj jako `feat: f`, wróć na `main` i zmerguj `feature` (fast-forward też OK).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=450,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'"],
                            ["git switch -c feature", "printf 'x\n' > f.txt", "git add f.txt",
                             "git commit -m 'feat: f'", "git switch main", "git merge feature"],
                            ["branch:main", "file:f.txt", "commit:feat: f", "cmd:git log --oneline | wc -l::2", 'mustcmd:git show-ref --verify --quiet refs/heads/feature && git merge-base --is-ancestor feature main && test "$(git show feature:f.txt)" = x && test "$(git show HEAD:f.txt)" = x && test "$(git log -1 --format=%s feature)" = "feat: f" && printf VERIFIED::VERIFIED', 'rc:0']),
             solution="git switch -c feature\necho x > f.txt\ngit add f.txt\n"
                      "git commit -m \"feat: f\"\ngit switch main\ngit merge feature",
         expect="git switch -c feature; ...; git commit -m 'feat: f'; git switch main; git merge feature")
]


def fill() -> None:
    register(_T)
