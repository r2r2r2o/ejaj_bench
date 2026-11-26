"""js-promise-all — JS: Promise.all vs allSettled

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-promise-all", domain="javascript", difficulty=2, lang="pl", title="JS: Promise.all vs allSettled",
         prompt=("Czym różni się `Promise.all` od `Promise.allSettled`? Co się dzieje, gdy jedna obietnica "
                 "zostanie odrzucona? Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=kw([("all przerywa", ["odrzuc", "reject", "błąd", "blad", "przeryw", "fail"]),
                       ("allSettled zbiera", ["wszystk", "status", "fulfilled", "rejected", "settled"]),
                       ("użycie", ["wszystkie", "niezależn", "niezalezn", "część", "czesc"])]),
         expect="`Promise.all` odrzuca natychmiast przy pierwszym błędzie (pozostałe wyniki przepadają). "
                "`Promise.allSettled` czeka na wszystkie i zwraca status każdej. AllSettled używaj, gdy częściowe "
                "sukcesy są OK.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = '`Promise.all` odrzuca natychmiast przy pierwszym błędzie (pozostałe wyniki przepadają). `Promise.allSettled` czeka na wszystkie i zwraca status każdej. AllSettled używaj, gdy częściowe sukcesy są OK.'
    register(_T)
