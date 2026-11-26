"""rx-pulapka-cena — Pułapka: przecinek vs kropka

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import evaluator as review_regex

_T: list[Task] = [
    Task(key="rx-pulapka-cena", domain="regex", difficulty=3, lang="pl", title="Pułapka: przecinek vs kropka",
         prompt=("Masz dopasować cenę „1 234,56 zł”. Dlaczego `\\d+,\\d{2}` jest błędne? "
                 "Podaj poprawny wzorzec w ```regex, uwzględniający separator tysięcy (spacja lub kropka)."),
         max_tokens=400,
         evaluator=review_regex("rx-pulapka-cena"),
         expect=r"^(?:\d{1,3}(?:[ .]\d{3})+|\d+),\d{2} zł$")
]


def fill() -> None:
    register(_T)
