"""crypto-cezar — Kryptografia: szyfr Cezara (+3)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="crypto-cezar", domain="kryptografia", difficulty=1, lang="pl",
         title="Kryptografia: szyfr Cezara (+3)",
         prompt=("Zaszyfruj słowo `KOMPUTER` szyfrem Cezara z przesunięciem +3 (alfabet łaciński). "
                 "Format: `Szyfrogram: <WIELKIE_LITERY>`."),
         max_tokens=200,
         evaluator=kw([("szyfrogram", ["nrpsxwhu"])]),
         expect="Szyfrogram: NRPSXWHU (K→N, O→R, M→P, ...).")
]


def fill() -> None:
    register(_T)
