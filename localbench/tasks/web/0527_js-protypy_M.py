"""js-protypy — JS: prototypy i class

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="js-protypy", domain="javascript", difficulty=3, lang="pl", title="JS: prototypy i class",
         prompt=("Dlaczego dodawanie metody do `Array.prototype` jest ryzykowne? Podaj dwa konkretne problemy "
                 "(`for...in`, kolizje z natywnymi). Maksymalnie 3 zdania."),
         max_tokens=400,
         evaluator=kw([("for in", ["for...in", "for in", "enumerab", "wyliczal"]),
                       ("kolizja", ["kolizj", "nadpis", "konflikt", "przyszł", "przyszl", "spec"]),
                       ("globalny", ["globaln", "wszystk", "każd", "kazd", "wszystkich tablic"])]),
         expect="Metoda staje się wyliczalna w `for...in` po wszystkich tablicach (psuje cudzy kod). Może nadpisać "
                "istniejącą/natwną metodę lub wejść w kolizję z przyszłą wersją języka. Działa globalnie na każdą tablicę.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = 'Metoda staje się wyliczalna w `for...in` po wszystkich tablicach (psuje cudzy kod). Może nadpisać istniejącą/natwną metodę lub wejść w kolizję z przyszłą wersją języka. Działa globalnie na każdą tablicę.'
    register(_T)
