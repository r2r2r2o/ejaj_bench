"""u-top-cyfry-2-1000 — Matematyka: suma cyfr liczby 2^1000

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-cyfry-2-1000", domain="matematyka", difficulty=4,
             title="Matematyka: suma cyfr liczby 2^1000",
             prompt=(
                 "Podaj sumę cyfr liczby 2^1000 (zapisanej dziesiętnie). "
                 "Format: `Suma: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(1366),
             expect="1366. 2^1000 ma 302 cyfry; suma ich wartości to 1366. "
                    "Pułapka: model liczący w float dostanie przybliżenie i złą sumę cyfr — "
                    "trzeba użyć liczb całkowitych dowolnej precyzji.",
             solution="Suma: 1366")
]


def fill() -> None:
    register(_T)
