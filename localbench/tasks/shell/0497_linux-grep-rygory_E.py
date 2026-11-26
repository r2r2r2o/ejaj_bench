"""linux-grep-rygory — Linux: grep — regexy i kontekst

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-grep-rygory", domain="linux", difficulty=2, lang="pl", title="Linux: grep — regexy i kontekst",
         prompt=("Napisz polecenie `grep`, które w `app.log` pokaże wszystkie linie z `ERROR` (nie `error` "
                 "wielkimi literami? uwaga: dokładnie słowo ERROR) wraz z 2 liniami kontekstu przed i po, "
                 "bez numerów linii. Podaj polecenie w ```bash."),
         max_tokens=500,
         evaluator=kw([("grep", ["grep"]), ("kontekst", ["-c 2", "-c2", "-b 2", "-a 2", "-c 2"]),
                       ("całe słowo", ["-w", "-w", "\\berror\\b", "\\bERROR\\b"])]),
         expect="grep -C 2 -w ERROR app.log")
]


def fill() -> None:
    register(_T)
