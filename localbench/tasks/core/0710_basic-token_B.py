"""basic-token — LLM: token — banalne

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-token", domain="llm", difficulty=1, lang="pl", title="LLM: token — banalne",
         prompt="Czym jest token w LLM? Jedno zdanie z przykładem.",
         max_tokens=200, evaluator=kw([("fragment", ["fragment", "część", "czesc", "podjednostk", "słowo", "slowo"]),
                                        ("przykład", ["przykład", "przyklad", "np.", "the", "jeden token"])]),
         expect="Token to fragment tekstu (słowo lub część słowa), np. „programowanie” może być 2-3 tokenami.")
]


def fill() -> None:
    register(_T)
