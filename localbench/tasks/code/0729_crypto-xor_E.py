"""crypto-xor — Kryptografia: XOR (klucz jednorazowy)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="crypto-xor", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: XOR (klucz jednorazowy)",
         prompt=("Zaszyfruj bajt 0x41 przez XOR z kluczem 0x20. Podaj wynik szesnastkowo i wyjaśnij jednym "
                 "zdaniem, dlaczego klucz jednorazowy musi być jednorazowy. "
                 "Format: `Wynik: 0x<hex>` + jedno zdanie."),
         max_tokens=300,
         evaluator=kw([("XOR", ["0x61", "61"]),
                       ("klucz jednorazowy", ["ponowne użycie", "ponowne uzycie", "wielokrotn",
                                              "odzyska", "ujawni", "ujawnia", "xor dwóch",
                                              "xor dwoch", "kryptoanaliz"])]),
         expect="Wynik: 0x61 — przy ponownym użyciu klucza XOR dwóch szyfrogramów znosi klucz i ujawnia "
                "relację między tekstami jawnymi.")
]


def fill() -> None:
    register(_T)
