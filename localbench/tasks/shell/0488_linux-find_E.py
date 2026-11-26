"""linux-find — Linux: find + exec

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-find", domain="linux", difficulty=2, lang="pl", title="Linux: find + exec",
         prompt=("Napisz polecenie `find`, które znajdzie w `/var/log` wszystkie pliki `.log` starsze niż 7 dni "
                 "i każdy usunie. Musi być bezpieczne przy pustej liście i obsługiwać nazwy ze spacjami.\n"
                 "Zwróć polecenie w ```bash."),
         max_tokens=350,
         evaluator=kw([("-name", ["-name", "-iname"]), ("-mtime", ["-mtime"]),
                       ("-delete/-exec", ["-delete", "-exec rm", "-exec rm -f"]), ("typ pliku", ["-type f"])]),
         expect="find /var/log -type f -name '*.log' -mtime +7 -delete")
]


def fill() -> None:
    register(_T)
