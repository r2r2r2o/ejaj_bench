"""vec-v-kat-vs-orientacja — Wektory: kąt a orientacja (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-v-kat-vs-orientacja", domain="wektory", difficulty=4, tags=["statyczna"],
             title="Wektory: kąt a orientacja (very hard)",
             prompt=(
                 "Dwa wektory w R² i R³ — czym różni się informacja o kącie? Kiedy kąt nie "
                 "wystarcza i czego brakuje?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["0", "180", "od 0 do 180", "zakres"],
                 ["znak", "zorientowan", "orientacj", "skrętnoś", "skretnos"],
                 ["iloczyn wektorowy", "wektorowy", "cross", "wyznacznik"],
                 ["prawo", "lewoskrętn", "lewoskretn", "prawoskrętn", "prawoskretn"],
                 ["cos", "cosinus", "kąt bez znaku", "kat bez znaku"],
             ]),
             solution=(
                 "Iloczyn skalarny daje kąt z zakresu OD 0 DO 180° i zawsze BEZ ZNAKU, bo cosinus "
                 "jest parzysty — nie odróżnia obrotu w lewo od obrotu w prawo. W R² informację "
                 "o ZORIENTOWANIU niesie WYZNACZNIK (2D odpowiednik iloczynu wektorowego), a w R³ "
                 "— ILOCZYN WEKTOROWY: jego zwrot mówi, czy układ jest PRAWOSKRĘTNY czy "
                 "LEWOSKRĘTNY. Dlatego sam kąt nie wystarcza, gdy ważny jest SKRĘTNOŚĆ."
             ),
             expect="Kąt z cosinusa jest w [0,180] i bez znaku; orientację daje wyznacznik/iloczyn wektorowy.")
]


def fill() -> None:
    register(_T)
