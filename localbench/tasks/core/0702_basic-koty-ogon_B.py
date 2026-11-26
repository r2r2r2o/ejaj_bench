"""basic-koty-ogon — Logika: prosta dedukcja

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-koty-ogon", domain="logika", difficulty=1, lang="pl", title="Logika: prosta dedukcja",
         prompt=("Wszystkie koty mają ogony. Filemon jest kotem. Czy Filemon ma ogon? Odpowiedz `Tak` lub `Nie` "
                 "i podaj jedno zdanie uzasadnienia."),
         max_tokens=200, evaluator=kw([("tak", ["tak", "yes"]), ("uzasadnienie", ["kot", "filemon", "wniosk", "sylogizm"])]),
         expect="Tak — Filemon jest kotem, a wszystkie koty mają ogony.")
]


def fill() -> None:
    register(_T)
