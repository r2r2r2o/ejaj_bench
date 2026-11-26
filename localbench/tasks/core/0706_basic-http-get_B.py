"""basic-http-get — Programowanie: GET vs POST

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-http-get", domain="programowanie", difficulty=1, lang="pl", title="Programowanie: GET vs POST",
         prompt="Czym różni się GET od POST w HTTP? Podaj dwie różnice (jedna na linię).",
         max_tokens=450, evaluator=kw([("parametry w url", ["url", "query", "parametr"]),
                                        ("ciało/bezpieczeństwo", ["ciało", "cialo", "body", "idempot", "cache", "widoczn"])]),
         expect="GET: parametry w URL, idempotentny, może być cache'owany. POST: dane w ciele, zwykle nieidempotentny, "
                "przeznaczony do tworzenia/zmiany.")
]


def fill() -> None:
    register(_T)
