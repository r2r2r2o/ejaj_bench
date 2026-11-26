"""linux-tar — Linux: tar bezpiecznie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-tar", domain="linux", difficulty=2, lang="pl", title="Linux: tar bezpiecznie",
         prompt=("Jak (1) spakować katalog `proj` do `proj.tar.gz`, (2) wypisać zawartość archiwum bez rozpakowania, "
                 "(3) rozpakować do katalogu `out`? Trzy polecenia w ```bash."),
         max_tokens=650,
         evaluator=kw([("create", ["-czf", "-c -z -f", "czvf", "tar -c", "tar czf"]),
                       ("list", ["-tf", "-tzf", "-t -f", "-tvf", "tar -t"]),
                       ("extract", ["-xzf", "-x -z -f", "-C out", "tar -x"])]),
         expect="tar -czf proj.tar.gz proj ; tar -tzf proj.tar.gz ; tar -xzf proj.tar.gz -C out")
]


def fill() -> None:
    register(_T)
