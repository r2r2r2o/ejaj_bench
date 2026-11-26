"""edge-regex-catastrophic — Edge case: catastrophic backtracking

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="edge-regex-catastrophic", domain="programowanie", difficulty=4, lang="pl", tags=["edge"],
         title="Edge case: catastrophic backtracking",
         prompt=("Wyrażenie `^(a+)+$` na stringu 'aaaa...a!' (30 znaków a i wykrzyknik) działa bardzo długo. "
                 "Wyjaśnij dlaczego (1 zdanie) i podaj bezpieczniejszy wzorzec o tym samym celu."),
         max_tokens=450,
         evaluator=kw([("backtracking", ["backtrack", "wstecz", "wykładnicz", "wykladnicz", "2^n", "kombinac"]),
                       ("poprawka", ["^a+$", "bez zagnieżdż", "bez zagniezdz", "atomic", "possessive", "[a]+", "\\Aa+\\Z"])]),
         expect="Zagnieżdżone kwantyfikatory (a+)+ powodują wykładniczy backtracking przy braku dopasowania. "
                "Bezpieczniej: `^a+$` (bez zagnieżdżenia) — dla pytania „tylko same 'a'” to wystarcza.")
]


def fill() -> None:
    register(_T)
