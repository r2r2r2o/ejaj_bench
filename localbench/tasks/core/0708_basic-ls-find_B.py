"""basic-ls-find — Linux: podstawowe polecenia

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-ls-find", domain="linux", difficulty=1, lang="pl", title="Linux: podstawowe polecenia",
         prompt=("Podaj polecenie: (1) wyświetl zawartość katalogu z rozmiarami, (2) zmień katalog na wyżej, "
                 "(3) wyświetl zawartość pliku `log.txt` w całości. Trzy linie w ```bash."),
         max_tokens=200, evaluator=kw([("ls -la", ["ls -la", "ls -l", "ll"]), ("cd ..", ["cd .."]),
                                        ("cat", ["cat", "less", "more"])]),
         expect="ls -la\ncd ..\ncat log.txt")
]


def fill() -> None:
    register(_T)
