"""git-cherry-pick — Git: przeniesienie commita

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

_T: list[Task] = [
    Task(key="git-cherry-pick", domain="git", difficulty=3, lang="pl", title="Git: przeniesienie commita",
         prompt=("Na branchu `feature` jest commit `fix: literówka` (hash widoczny w `git log`). Chcesz przenieść "
                 "tylko ten commit na `main`. Napisz polecenia (uwzględnij przełączenie branchy).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=450,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
                             "git checkout -q -b feature", "printf 'f\n' > f.txt && git add . && git commit -qm 'feat: nowe'",
                             "printf 'fix\n' > fix.txt && git add . && git commit -qm 'fix: literówka'",
                             "git checkout -q main"],
                            ["git cherry-pick feature"],
                            ["branch:main", "file:fix.txt", "commit:fix: literówka", 'mustcmd:test "$(git rev-list --count HEAD)" = 2 && test "$(git log -1 --format=%s)" = "fix: literówka" && test "$(git show HEAD:fix.txt)" = fix && test "$(git diff --name-only HEAD^ HEAD)" = fix.txt && ! git cat-file -e HEAD:f.txt 2>/dev/null && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git checkout main\ngit cherry-pick feature",
         expect="git checkout main && git cherry-pick feature (lub git cherry-pick <hash> po sprawdzeniu git log feature)")
]


def fill() -> None:
    register(_T)
