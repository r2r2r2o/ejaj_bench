"""git-reflog-ratunek — Edge case: odzyskanie po reset --hard

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-reflog-ratunek", domain="git", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: odzyskanie po reset --hard",
         prompt=("Zrobiłeś `git reset --hard HEAD~3` i zniknęły 3 commity. Jak je odzyskać? Podaj polecenia "
                 "(reflog + branch/reset) w ```bash i wyjaśnij, dlaczego dane nadal istnieją."),
         max_tokens=600,
         evaluator=kw([("reflog", ["reflog"]), ("reset/branch", ["reset --hard", "branch", "checkout"]),
                       ("dlaczego", ["obiekt", "niedostęp", "niedostep", "garbage", "gc", "wskaźnik", "wskaznik"])]),
         expect="git reflog → znajdź hash sprzed resetu → git reset --hard <hash> (albo git branch odzyskany <hash>). "
                "Commity nadal istnieją jako obiekty w bazie; reset tylko przesunął wskaźnik, a gc usuwa je później.")
]


def fill() -> None:
    register(_T)
