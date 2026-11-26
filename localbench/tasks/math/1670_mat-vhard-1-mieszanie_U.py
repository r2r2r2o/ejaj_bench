"""mat-vhard-1-mieszanie — Matematyka: mieszanie roztworów (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-vhard-1-mieszanie", domain="matematyka", difficulty=5,
             title="Matematyka: mieszanie roztworów (ekstremalne)",
             prompt=("Masz 6 litrów roztworu 40%. Ile litrów czystej wody trzeba dolać, żeby "
                     "otrzymać roztwór 15%? Podaj liczbę litrów."),
             max_tokens=500,
             evaluator=number_is(10.0, tol=0.05),
             expect="10 litrów. Substancji jest 0,40 × 6 = 2,4 l (bez zmian). Ma to być 15% nowej "
                    "objętości: 2,4 / 0,15 = 16 l, więc dolać 16 − 6 = 10 l. Wynik 10 NIE "
                    "występuje w treści — nie da się go odczytać. Pułapka: liczenie procentu "
                    "od 6 l zamiast od nowej objętości (wtedy wychodzi 10,4 — błędnie).",
             solution="Ilość substancji: 0,40 × 6 = 2,4 l — nie zmienia się po dolaniu wody. "
                      "Nowa objętość V spełnia 2,4/V = 0,15, więc V = 16 l. Dolać 16 − 6 = 10 l.")
]


def fill() -> None:
    register(_T)
