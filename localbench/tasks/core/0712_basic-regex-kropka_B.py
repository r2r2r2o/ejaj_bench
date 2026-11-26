"""basic-regex-kropka — Regex: co robi kropka

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-regex-kropka", domain="regex", difficulty=1, lang="pl", title="Regex: co robi kropka",
         prompt="Co dopasowuje `.` w regexie i jak dopasować literalną kropkę? Jedno zdanie dla każdego.",
         max_tokens=200, evaluator=kw([("dowolny znak", ["dowoln", "any", "jeden znak", "znak (z wyjątkiem", "poza nowa"]),
                                        ("escape", ["\\.", "escape", "backslash", "\\."])]),
         expect="`.` dopasowuje dowolny znak poza nową linią; literalną kropkę zapisujemy `\\.`.")
]


def fill() -> None:
    register(_T)
