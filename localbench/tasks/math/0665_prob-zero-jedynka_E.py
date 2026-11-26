"""prob-zero-jedynka — Edge case: prawdopodobienstwo 0 i 1

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="prob-zero-jedynka", domain="prawdopodobienstwo", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: prawdopodobienstwo 0 i 1",
         prompt=("Czy zdarzenie o prawdopodobieństwie 0 jest niemożliwe? Podaj kontrprzykład z rozkładu ciągłego "
                 "i wyjaśnij różnicę między „niemożliwe” a „prawdopodobienstwo 0”."),
         max_tokens=550,
         evaluator=kw([("ciągły", ["ciągł", "ciagl", "rozkład", "rozkad", "jednostajn", "normaln"]),
                       ("punkt", ["punkt", "dokładn", "dokadn", "konkretn", "jedna wartość", "jedna wartosc"]),
                       ("różnica", ["niemożliw", "niemozliw", "miara", "zdarzenie", "gęstoś", "gestos"])]),
         expect="Nie — w rozkładzie ciągłym każdej konkretnej wartości (np. dokładnie 1,5 s) odpowiada "
                "prawdopodobienstwo 0, a zdarzenie jest możliwe. P(∅) = 0, ale nie odwrotnie; „niemożliwe” "
                "to zbiór pusty, p = 0 opisuje miarę.")
]


def fill() -> None:
    register(_T)
