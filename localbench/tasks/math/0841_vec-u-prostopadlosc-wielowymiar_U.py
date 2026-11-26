"""vec-u-prostopadlosc-wielowymiar — Wektory: dopełnienie ortogonalne w R⁴ (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-u-prostopadlosc-wielowymiar", domain="wektory", difficulty=5, tags=["statyczna"],
             title="Wektory: dopełnienie ortogonalne w R⁴ (ultra hard)",
             prompt=(
                 "W R⁴ masz podprzestrzeń rozpiętą na dwóch wektorach. Jak znaleźć wymiar jej "
                 "dopełnienia ortogonalnego i jak je opisać?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["rząd", "rzęd", "rzed", "rank"],
                 ["4 − r", "4 - r", "4-r", "4 − rank", "4 - rank", "n − r", "n - r", "n-r"],
                 ["jądr", "jadr", "kernel", "null space", "przestrzeń zerowa"],
                 ["układ jednorodny", "uklad jednorodny", "= 0", "=0", "ax = 0", "ax=0"],
             ]),
             solution=(
                 "Nie zakładając niezależności, nie da się podać jednej liczby. "
                 "Utwórz macierz A, której wierszami są oba wektory; niech r = rank(A). "
                 "Wymiar dopełnienia to 4 - r, a samo dopełnienie to jądro układu "
                 "jednorodnego Ax = 0, czyli a·x = 0 i b·x = 0. Dla dwóch wektorów "
                 "niezależnych r = 2 i wymiar wynosi 2; dla dwóch identycznych niezerowych "
                 "r = 1 i wymiar wynosi 3; dla dwóch zerowych r = 0 i wymiar wynosi 4."
             ),
             expect="Wymiar 4 − rank(A); dopełnienie to jądro układu Ax = 0. Wynik 2 wymaga niezależności.")
]


def fill() -> None:
    register(_T)
