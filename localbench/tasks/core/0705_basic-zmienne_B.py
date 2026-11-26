"""basic-zmienne — Programowanie: zmienna vs stała

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-zmienne", domain="programowanie", difficulty=1, lang="pl", title="Programowanie: zmienna vs stała",
         prompt="Czym różni się zmienna (`let`/`var`) od stałej (`const`) w JavaScript? Jedno zdanie.",
         max_tokens=200, evaluator=kw([("przypisanie", ["przypis", "nie można", "nie mozna", "zmieni", "reassign"]),
                                        ("referencja", ["referencj", "obiekt", "mutac", "zawartość", "zawartosc"])]),
         expect="`const` nie pozwala ponownie przypisać wiązania, ale obiekt pod referencją wciąż można mutować; "
                "`let`/`var` można przypisać ponownie.")
]


def fill() -> None:
    register(_T)
