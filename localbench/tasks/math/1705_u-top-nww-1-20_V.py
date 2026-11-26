"""u-top-nww-1-20 — Matematyka: najmniejsza liczba podzielna przez 1..20

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-nww-1-20", domain="matematyka", difficulty=4,
             title="Matematyka: najmniejsza liczba podzielna przez 1..20",
             prompt=(
                 "Podaj najmniejszą liczbę całkowitą dodatnią podzielną bez reszty przez KAŻDĄ "
                 "liczbę od 1 do 20. Format: `Liczba: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(232792560),
             expect="232792560 = NWW(1..20) = 2^4 · 3^2 · 5 · 7 · 11 · 13 · 17 · 19. "
                    "Nie wystarczy 20! — chodzi o NAJMNIEJSZĄ taką liczbę.",
             solution="Liczba: 232792560")
]


def fill() -> None:
    register(_T)
