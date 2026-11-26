"""git-blame-log — Git: kto zmienił linię

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-blame-log", domain="git", difficulty=2, lang="pl", title="Git: kto zmienił linię",
         prompt=("W pliku `a.txt` linia 1 została zmieniona. Podaj polecenia, które wskażą autora tej zmiany "
                 "oraz commit, w którym linia powstała, wraz z krótkim hashem i datą. Dwa polecenia w ```bash."),
         max_tokens=550,
         evaluator=kw([("blame", ["git blame"]), ("-l lub -L 1", ["-l", "-l 1", "-l1", "-sl", "-lsl"]),
                       ("log -p/-S", ["git log", "-p", "--oneline", "-s", "-l"]),
                       ("hash+data", ["--date", "-h", "--pretty", "short", "abbrev", "date", "data", "format", "iso",
                                        "git blame", "git log", "%h", "%ad", "-L"])]),
         expect="git blame -L 1,1 a.txt oraz git log -p -L 1,1:a.txt (albo git log -S 'zmieniona treść' --oneline)")
]


def fill() -> None:
    register(_T)
