"""u-top-zera-silnia — Matematyka: ile zer na końcu 100!

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-zera-silnia", domain="matematyka", difficulty=4,
             title="Matematyka: ile zer na końcu 100!",
             prompt=(
                 "Ile zer na końcu ma zapis dziesiętny liczby 100! (silnia)? "
                 "Format: `Zer: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(24),
             expect="24. Zera biorą się z par 2·5, a piątek jest mniej: 100/5 + 100/25 "
                    "= 20 + 4 = 24. Pułapka: podać 20 i pominąć wielokrotności 25.",
             solution="Zer: 24")
]


def fill() -> None:
    register(_T)
