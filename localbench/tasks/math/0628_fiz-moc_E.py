"""fiz-moc — Fizyka: moc i praca

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-moc", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: moc i praca",
         prompt=("Silnik podnosi 50 kg na wysokość 6 m w 4 s (g = 10 m/s²). Jaka jest średnia moc? "
                 "Format: `P = <liczba> W`."),
         max_tokens=700,
         evaluator=has_num(750, 0.5, ["w", "wat", "moc"]),
         expect="P = 750 W (W = mgh = 3000 J, P = 3000/4).")
]


def fill() -> None:
    register(_T)
