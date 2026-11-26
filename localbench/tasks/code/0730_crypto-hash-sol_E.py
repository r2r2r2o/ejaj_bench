"""crypto-hash-sol — Kryptografia: sól w hashowaniu haseł

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="crypto-hash-sol", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: sól w hashowaniu haseł",
         prompt=("Dlaczego do haseł używa się soli (salt) i wolnych funkcji (bcrypt/argon2) zamiast samego "
                 "SHA-256? Podaj dwa powody."),
         max_tokens=400,
         evaluator=kw([("sól", ["sól", "sol ", "sol.", "unikaln", "losow"]),
                       ("tęczowe tablice", ["tęczow", "teczow", "rainbow", "gotow", "precomput",
                                            "słownikow", "slownikow"]),
                       ("wolna funkcja", ["wolniejsz", "wolny", "wolne", "koszt", "iterac", "liczbę rund",
                                          "liczbe rund", "argon", "bcrypt"])]),
         expect="Sól nadaje unikalne hashe (blokuje tęczowe tablice i identyczne hashe), a wolna funkcja "
                "z kosztem/iteracjami utrudnia atak siłowy.")
]


def fill() -> None:
    register(_T)
