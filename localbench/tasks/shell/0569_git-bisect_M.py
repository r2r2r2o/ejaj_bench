"""git-bisect — Git: znajdowanie commita z błędem

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-bisect", domain="git", difficulty=3, lang="pl", title="Git: znajdowanie commita z błędem",
         prompt=("Wiesz, że commit `init` działa, a `trzeci` nie. Opisz algorytm `git bisect` w 4 krokach: "
                 "start, oznaczenie dobrego, złego, sprawdzenie i zakończenie. Podaj konkretne komendy.\n"
                 "Polecenia w ```bash."),
         max_tokens=500,
         evaluator=kw([("start", ["git bisect start"]), ("good", ["git bisect good"]),
                       ("bad", ["git bisect bad"]), ("reset", ["git bisect reset"])]),
         expect="git bisect start; git bisect good <hash>; git bisect bad <hash>; test; powtarzaj good/bad; "
                "git bisect reset")
]


def fill() -> None:
    register(_T)
