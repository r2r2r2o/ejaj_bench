"""git-commit-amend — Git: poprawka ostatniego commita

Poziom E (easy). Plik wygenerowany w podziale P3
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
    Task(key="git-commit-amend", domain="git", difficulty=2, lang="pl", title="Git: poprawka ostatniego commita",
         prompt=("Ostatni commit ma zły komunikat `init2` i brakuje w nim pliku `b.txt` (istnieje w katalogu, "
                 "nie jest w indeksie). Napisz polecenia, które dodadzą plik do ostatniego commita i zmienią "
                 "jego treść na `feat: dodaj b`, bez tworzenia nowego commita.\nZwróć polecenia w ```bash."),
         max_tokens=400,
         evaluator=git_eval(SETUP_BASIC[:2] + ["rm -f b.txt && printf 'x\n' > x.txt && git add x.txt && git commit -qm 'init2'",
                                               "printf 'b\n' > b.txt"],
                            ["git add b.txt && git commit --amend -m 'feat: dodaj b'"],
                            ["commit:feat: dodaj b", "file:b.txt", "cmd:git log --oneline | wc -l::2", 'mustcmd:git cat-file -e HEAD:b.txt && test "$(git show HEAD:b.txt)" = b && test "$(git show HEAD:x.txt)" = x && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git add b.txt\ngit commit --amend -m \"feat: dodaj b\"",
         expect="git add b.txt && git commit --amend -m 'feat: dodaj b' — poprawia ostatni commit (2 commity razem, nie 3).")
]


def fill() -> None:
    register(_T)
