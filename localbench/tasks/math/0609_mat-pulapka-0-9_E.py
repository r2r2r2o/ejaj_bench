"""mat-pulapka-0-9 — Pułapka: 0.1 + 0.2

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw
import math

_T: list[Task] = [
    Task(key="mat-pulapka-0-9", domain="matematyka", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: 0.1 + 0.2",
         prompt=("Dlaczego w Pythonie `0.1 + 0.2 == 0.3` daje `False`? Podaj wynik `0.1+0.2` z 17 cyframi i sposób "
                 "porównywania liczb zmiennoprzecinkowych (jedna funkcja z `math`)."),
         max_tokens=650,
         evaluator=kw([("binarne", ["binarn", "ieee", "float", "nie da się", "niedokładn", "niedokladn", "2^-"]),
                       ("wynik", ["0.30000000000000004", "0.3000000000000000", "30000000000000004"]),
                       ("isclose", ["isclose", "tolerancj", "epsilon", "ulp"])]),
         expect="0.30000000000000004 — ułamki dziesiętne nie są dokładnie reprezentowalne binarnie (IEEE 754). "
                "Porównuj przez `math.isclose(a, b, rel_tol=1e-9)`.")
]


def fill() -> None:
    register(_T)
