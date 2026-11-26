"""linux-procesy — Linux: procesy i sygnały

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-procesy", domain="linux", difficulty=2, lang="pl", title="Linux: procesy i sygnały",
         prompt=("Czym różni się `kill -15` od `kill -9`? Kiedy użyć którego i dlaczego `-9` bywa szkodliwe? "
                 "Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=kw([("sigterm", ["sigterm", "sygnał 15", "sygnal 15", "grzeczn", "prosi proces", "można przechwyc"]),
                       ("sigkill", ["sigkill", "sygnał 9", "sygnal 9", "natychmiast", "nie można przechwyc", "tward"]),
                       ("szkoda -9", ["zwolnien", "zasob", "lock", "czyszczen", "niedokończon", "niedokonczon"])]),
         expect="-15 (SIGTERM) prosi proces o zakończenie — proces może posprzątać i wyjść. -9 (SIGKILL) zabija "
                "natychmiast, bez możliwości przechwycenia; szkodliwe, bo może zostawić locki, pliki tymczasowe "
                "i niedokończone transakcje.")
]


def fill() -> None:
    register(_T)
