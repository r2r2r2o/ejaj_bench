"""basic-html — Wiedza: HTML — podstawy

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-html", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: HTML — podstawy",
         prompt=("Co robi znacznik `<head>` w HTML i czym różni się od `<header>`? Dwa zdania."),
         max_tokens=250, evaluator=kw([("meta", ["meta", "metadan", "tytuł", "tytul", "style", "skrypt", "nie wyświetla"]),
                                       ("header", ["sekcj", "nagłówek", "naglowek", "treści", "tresci", "widoczn"])]),
         expect="<head> zawiera metadane (tytuł, style, skrypty) niewidoczne w treści; <header> to widoczny "
                "nagłówek sekcji/strony.")
]


def fill() -> None:
    register(_T)
