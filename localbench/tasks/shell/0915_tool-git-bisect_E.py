"""tool-git-bisect — Narzędzia: git bisect

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-git-bisect", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: git bisect",
         prompt=("Jak znaleźć commit, który wprowadził błąd, mając dobry commit `v1.0` i zły `HEAD`? "
                 "Podaj sekwencję poleceń bisect. Format: blok ```bash."),
         max_tokens=1050,
         evaluator=kw([("start", ["bisect start"]), ("bad", ["bisect bad"]), ("good", ["bisect good"]),
                       ("reset", ["bisect reset"])]),
         expect="```bash\\ngit bisect start\\ngit bisect bad\\ngit bisect good v1.0\\n"
                "# testuj kolejne commity: git bisect good / git bisect bad\\ngit bisect reset\\n```")
]


def fill() -> None:
    register(_T)
