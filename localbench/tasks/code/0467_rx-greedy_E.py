"""rx-greedy — Regex: greedy vs lazy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="rx-greedy", domain="regex", difficulty=2, lang="pl", title="Regex: greedy vs lazy",
         prompt=("Czym różni się `.*` od `.*?`? Dla tekstu `<a><b>` wskaż, co dopasuje `<.*>` a co `<.*?>`. "
                 "Format: `greedy: <...>, lazy: <...>`"),
         max_tokens=550,
         evaluator=kw([("greedy cały", ["<a><b>", "a><b"]), ("lazy pierwszy", ["<a>"]),
                       ("wyjaśnienie", ["zachłann", "zachlan", "greedy", "leniw", "lazy", "najdłuższ", "najdluzsz", "minimaln"])]),
         expect="greedy: <a><b> (bierze najdłuższe możliwe dopasowanie), lazy: <a> (kończy na pierwszym >).")
]


def fill() -> None:
    register(_T)
