"""ps-pulapka-pojedyncze-cudzyslowy — Pułapka PowerShell: cudzysłowy pojedyncze vs podwójne

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ps-pulapka-pojedyncze-cudzyslowy", domain="powershell", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka PowerShell: cudzysłowy pojedyncze vs podwójne",
             prompt=("Jaka jest różnica między `'$env:PATH'` a `\"$env:PATH\"` w PowerShell? "
                     "Który zapis rozwinie zmienną i dlaczego?"),
             max_tokens=400,
             evaluator=must_have([["podwojn", "double", "\"", "rozwij", "interpolacj"],
                                  ["pojedyncz", "single", "'", "literaln", "doslown"]]),
             expect="Podwójne cudzysłowy rozwijają zmienne i wyrażenia (`\"$env:PATH\"` daje wartość), "
                    "pojedyncze są literalne (`'$env:PATH'` to dosłownie ten tekst).")
]


def fill() -> None:
    register(_T)
