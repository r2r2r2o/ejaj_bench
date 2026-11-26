"""rx-flagi — Regex: flagi

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw
import re

_T: list[Task] = [
    Task(key="rx-flagi", domain="regex", difficulty=2, lang="pl", title="Regex: flagi",
         prompt=("Co robią flagi `re.IGNORECASE`, `re.MULTILINE` i `re.DOTALL`? Podaj po jednym zdaniu, "
                 "a dla `re.MULTILINE` podaj, jak zmienia działanie `^` i `$`."),
         max_tokens=300,
         evaluator=kw([("ignor", ["wielkoś", "wielkos", "case", "ignor"]),
                       ("multiline", ["każdej linii", "kazdej linii", "początku linii", "poczatku linii",
                                      "koniec każdej", "multiline"]),
                       ("dotall", ["nowej linii", "nowa linia", "znak nowej", "dotall", "wszystkie znaki"])]),
         expect="IGNORECASE: ignoruje wielkość liter. MULTILINE: ^ i $ dopasowują początek/koniec każdej linii, "
                "nie całego stringa. DOTALL: `.` dopasowuje też znak nowej linii.")
]


def fill() -> None:
    register(_T)
