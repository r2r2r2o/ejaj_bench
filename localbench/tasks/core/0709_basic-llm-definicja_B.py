"""basic-llm-definicja — LLM: co to jest

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-llm-definicja", domain="llm", difficulty=1, lang="pl", title="LLM: co to jest",
         prompt=("Czym jest LLM (large language model)? Wyjaśnij w jednym-dwóch zdaniach, jak się go trenuje "
                 "(następny token)."),
         max_tokens=250, evaluator=kw([("duży model", ["duż", "duz", "milion", "miliard", "parametr"]),
                                        ("następny token", ["następn", "nastepn", "kolejn", "przewiduj", "predykcj", "probabilist"])]),
         expect="Duży model językowy: sieć neuronowa (transformer) z wieloma parametrami, trenowana na "
                "przewidywanie kolejnego tokenu w tekście.")
]


def fill() -> None:
    register(_T)
