"""rx-pesel — Regex: walidacja PESEL

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import rx

_T: list[Task] = [
    Task(key="rx-pesel", domain="regex", difficulty=2, lang="pl", title="Regex: walidacja PESEL",
         prompt=("Napisz wyrażenie regularne dopasowujące **poprawnie sformatowany** PESEL (11 cyfr) "
                 "jako cały string. Zwróć sam wzorzec w ```regex."),
         max_tokens=350,
         evaluator=rx([("44051401359", True), ("12345678901", True), ("1234567890", False),
                       ("123456789012", False), ("4405140135a", False)]),
         expect=r"^\d{11}$")
]


def fill() -> None:
    register(_T)
