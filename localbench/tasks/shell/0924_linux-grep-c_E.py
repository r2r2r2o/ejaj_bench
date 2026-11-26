"""linux-grep-c — Linux: liczba pasujących linii

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-grep-c", domain="linux", difficulty=2, lang="pl",
         title="Linux: liczba pasujących linii",
         prompt=("Jak policzyć w `app.log` linie zaczynające się od `ERROR`? Podaj polecenie i wyjaśnij "
                 "znaczenie `^`. Format: blok ```bash."),
         max_tokens=650,
         evaluator=kw([("grep", ["grep -c", "grep --count", "grep -c '^error'", "grep -c \"^error\""]),
                       ("kotwica", ["początek", "poczatek", "początku", "poczatku", "anchor", "kotwic"])]),
         expect="```bash\ngrep -c '^ERROR' app.log   # ^ = początek linii\n```")
]


def fill() -> None:
    register(_T)
