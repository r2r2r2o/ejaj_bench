"""rx-nazwane-grupy — Regex: nazwane grupy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.regex_review import named_groups

_T: list[Task] = [
    Task(key="rx-nazwane-grupy", domain="regex", difficulty=3, lang="pl", title="Regex: nazwane grupy",
         prompt=("Napisz wzorzec z **nazwanymi grupami** wyciągający z logu `2026-11-10 ERROR user=jan` datę, "
                 "poziom i użytkownika. Zwróć wzorzec w ```regex oraz jedno zdanie, jak odczytać grupy w Pythonie."),
         max_tokens=350,
         evaluator=named_groups,
         expect=r"(?P<data>\d{4}-\d{2}-\d{2}) (?P<poziom>[A-Z]+) user=(?P<user>\w+) ; m.group('data') / m.groupdict()")
]


def fill() -> None:
    register(_T)
