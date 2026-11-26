"""u-top-rozklad-liczba — Matematyka: rozkład 123456789 na czynniki pierwsze

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="u-top-rozklad-liczba", domain="matematyka", difficulty=5,
             title="Matematyka: rozkład 123456789 na czynniki pierwsze",
             prompt=(
                 "Rozłóż liczbę 123456789 na czynniki PIERWSZE i podaj wynik w formacie "
                 "`Rozkład: p1 × p2 × ...` (rosnąco, z powtórzeniami)."
             ),
             max_tokens=500,
             evaluator=must_have([["3 × 3 × 3607 × 3803"]]),
             expect="3 × 3 × 3607 × 3803. Suma cyfr 123456789 = 45, więc liczba dzieli się "
                    "przez 9: 123456789 = 9 · 13717421 = 9 · 3607 · 3803, a 3607 i 3803 są "
                    "pierwsze. Pułapka: uznać 13717421 za pierwszą.",
             solution="Rozkład: 3 × 3 × 3607 × 3803")
]


def fill() -> None:
    register(_T)
