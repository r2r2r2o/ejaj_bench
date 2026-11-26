"""linux-sed — Linux: sed — zamiana w pliku

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-sed", domain="linux", difficulty=2, lang="pl", title="Linux: sed — zamiana w pliku",
         prompt=("Zamień w pliku `conf.ini` wszystkie wystąpienia `localhost` na `0.0.0.0`, zapisując zmiany "
                 "bezpośrednio w pliku, z kopią zapasową `.bak`. Podaj polecenie i wyjaśnij flagę `-i` (1 zdanie)."),
         max_tokens=350,
         evaluator=kw([("sed", ["sed"]), ("in-place", ["-i"]), ("backup", [".bak", "backup", "kopi"]),
                       ("zamiana globalna", ["/g", "globaln", "wszystkie wystąpienia", "wszystkie wystapienia"])]),
         expect="sed -i.bak 's/localhost/0.0.0.0/g' conf.ini  — flaga -i modyfikuje plik w miejscu (sufiks tworzy kopię).")
]


def fill() -> None:
    register(_T)
