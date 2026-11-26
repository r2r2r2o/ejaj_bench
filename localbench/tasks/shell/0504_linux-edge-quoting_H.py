"""linux-edge-quoting — Edge case: cytowanie i word splitting

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-edge-quoting", domain="linux", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: cytowanie i word splitting",
         prompt=("Dlaczego `for f in $lista` psuje nazwy ze spacjami, a `for f in \"$lista\"` też nie działa "
                 "poprawnie? Jak poprawnie iterować po nazwach plików w bashu? Podaj poprawny fragment kodu "
                 "w ```bash."),
         max_tokens=550,
         evaluator=kw([("word splitting", ["word splitting", "rozdziel", "spacj", "ifn", "ifs"]),
                       ("cudzysłow", ["cudzysłow", "cudzyslow", "quotes", "\"$f\""]),
                       ("null glob / tablica", ["nullglob", "tablic", "array", "find -print0", "mapfile", "-print0"])]),
         expect="Bez cudzysłowów bash dzieli wartość po IFS (spacje), więc nazwa ze spacją rozpada się na kawałki. "
                "Cudzysłów wokół całej zmiennej z listą daje jeden element. Poprawnie: tablica (`mapfile -d '' -t arr < <(find ... -print0)`) "
                "i `for f in \"${arr[@]}\"`, albo `find ... -print0 | while IFS= read -r -d '' f`.")
]


def fill() -> None:
    register(_T)
