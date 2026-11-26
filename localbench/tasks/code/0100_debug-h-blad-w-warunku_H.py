"""debug-h-blad-w-warunku — Debug: warunek zawsze prawdziwy (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-h-blad-w-warunku", domain="debug", difficulty=3, tags=["edge", "statyczna"],
             title="Debug: warunek zawsze prawdziwy (hard)",
             prompt=(
                 "Funkcja zwraca wynik dla wszystkich elementów, choć miała filtrować. W kodzie "
                 "jest `if x >= 0 or x <= 10`. Co jest źle i jak formułować takie warunki?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["zawsze prawdziw", "zawsze prawdziwy", "tautolog", "zawsze spełnion", "zawsze spelnion"],
                 # `i` USUNIĘTE: jednoliterowy spójnik trafiał w KAŻDE zdanie
                 # („kontekstu i od wymagań” — 8/8 próbek śmieci). Zostaje `and`,
                 # bo to konkretna konstrukcja, której zadanie dotyczy.
                 ["and", "koniunkcj", "spójnik", "spojnik"],
                 ["zakres", "przedział", "przedzial", "od do", "dolna i górna"],
                 ["negacj", "zanegowan", "poza zakresem", "poza przedzialem", "warunek odwrot"],
             ]),
             solution=(
                 "Warunek `x >= 0 or x <= 10` jest TAUTOLOGIĄ — każda liczba spełnia jedną z "
                 "części, więc `if` jest ZAWSZE PRAWDZIWY. Do sprawdzania, czy wartość mieści "
                 "się w PRZEDZIALE, potrzebna jest KONIUNKCJA (`and`): `0 <= x <= 10`. Jeśli "
                 "chcesz wykluczyć zakres, użyj NEGACJI: `x < 0 or x > 10`."
             ),
             expect="`or` zamiast `and` daje tautologię; przedział wymaga koniunkcji.")
]


def fill() -> None:
    register(_T)
