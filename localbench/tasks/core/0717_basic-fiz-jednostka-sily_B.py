"""basic-fiz-jednostka-sily — Fizyka: jednostki (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-fiz-jednostka-sily", domain="fizyka", difficulty=1, lang="pl", title="Fizyka: jednostki (banalne)",
         prompt="Podaj jednostkę SI siły, energii i mocy (trzy nazwy). Format: `Siła: X, Energia: Y, Moc: Z`.",
         max_tokens=200, evaluator=kw([("niuton", ["niuton", "newton"]), ("dżul", ["dżul", "dzul", "joule"]),
                                        ("wat", ["wat", "watt"])]),
         expect="Siła: niuton (N), Energia: dżul (J), Moc: wat (W).")
]


def fill() -> None:
    register(_T)
