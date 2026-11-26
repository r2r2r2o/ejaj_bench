"""crypto-vigenere — Kryptografia: szyfr Vigenère'a

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="crypto-vigenere", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: szyfr Vigenère'a",
         prompt=("Zaszyfruj `ATTACKATDAWN` szyfrem Vigenère'a z kluczem `LEMON` (A=0). "
                 "Format: `Szyfrogram: <WIELKIE_LITERY>`."),
         max_tokens=300,
         evaluator=kw([("szyfrogram", ["lxfopvefrnhr"])]),
         expect="Szyfrogram: LXFOPVEFRNHR.")
]


def fill() -> None:
    register(_T)
