"""git-rebase-interactive — Git: squash dwóch commitów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

SETUP_BASIC = [
    "git init -q -b main",
    "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
    "printf 'b\n' > b.txt && git add . && git commit -qm 'drugi'",
    "printf 'c\n' > c.txt && git add . && git commit -qm 'trzeci'",
]

_T: list[Task] = [
    Task(key="git-rebase-interactive", domain="git", difficulty=3, lang="pl", title="Git: squash dwóch commitów",
         prompt=("Masz 3 commity: `init`, `feat: a`, `feat: b`. Chcesz połączyć dwa ostatnie w jeden o treści "
                 "`feat: a+b`. Podaj polecenie rebase (bez interaktywnego edytora — użyj `GIT_SEQUENCE_EDITOR`) "
                 "lub inne podejście z `reset`.\nZwróć polecenia w ```bash."),
         max_tokens=600,
         evaluator=git_eval(SETUP_BASIC,
                            ["git reset --soft HEAD~2 && git commit -m 'feat: a+b'"],
                            ["commit:feat: a+b", "cmd:git log --oneline | wc -l::2", 'mustcmd:test "$(git show HEAD:b.txt)" = b && test "$(git show HEAD:c.txt)" = c && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git reset --soft HEAD~2\ngit commit -m \"feat: a+b\"",
         expect="git reset --soft HEAD~2 && git commit -m 'feat: a+b' (albo rebase -i z fixup i GIT_SEQUENCE_EDITOR).")
]


def fill() -> None:
    register(_T)
