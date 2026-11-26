"""linux-edge-pusty-glob — Edge case: pusty glob w bashu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-edge-pusty-glob", domain="linux", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: pusty glob w bashu",
         prompt=("Masz skrypt `for f in *.csv; do process \"$f\"; done`. Co się stanie, gdy w katalogu nie ma "
                 "żadnego CSV? Jak to naprawić w bashu (2 sposoby, w tym `-e` i `nullglob`)?"),
         max_tokens=1000,
         evaluator=kw([("literal", ["*.csv", "dosłown", "doslown", "niezmienion", "literaln"]),
                       ("shopt/nullglob", ["nullglob", "shopt"]),
                       ("test -e/continue", ["[ -e", "-f", "test", "continue", "istnieje"])]),
         expect="Bez dopasowań bash zostawia literalne `*.csv`, więc `process \"*.csv\"` dostanie nazwę ze "
                "gwiazdką. Naprawa: `shopt -s nullglob` albo `[ -e \"$f\" ] || continue` w pętli.")
]


def fill() -> None:
    register(_T)
