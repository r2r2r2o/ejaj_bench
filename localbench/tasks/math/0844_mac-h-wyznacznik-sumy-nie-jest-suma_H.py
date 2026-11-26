"""mac-h-wyznacznik-sumy-nie-jest-suma — Macierze: wyznacznik sumy to nie suma wyznaczników (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-h-wyznacznik-sumy-nie-jest-suma", domain="macierze",
             difficulty=3, tags=["edge"],
             title="Macierze: wyznacznik sumy to nie suma wyznaczników (H)",
             prompt=(
                 "Student liczy wyznacznik macierzy A + B i korzysta z reguły „det(A + B) = "
                 "det A + det B”, bo tak samo działa przecież mnożenie przez skalar. "
                 "Dla A = [[1, 0], [0, 1]] i B = [[1, 0], [0, 1]] wychodzi mu 1 + 1 = 2. "
                 "Policz poprawnie i wyjaśnij, która operacja naprawdę jest liniowa."
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["4"],
                 ["[[2, 0], [0, 2]]", "2 0", "macierz 2i", "2·i", "2i", "dwa razy"],
                 ["nie jest liniow", "nie jest liniowy", "nieliniow", "nie jest addytywn"],
                 ["mnożenie przez skalar", "mnozenie przez skalar", "skalar", "det(ka)", "det(ca)"],
                 ["wyznacznik", "det"],
             ]),
             solution=(
                 "Poprawna odpowiedź to 4. Suma macierzy to [[2, 0], [0, 2]], czyli 2 razy "
                 "macierz jednostkowa, a WYZNACZNIK takiej macierzy wynosi 2 × 2 = 4. Reguła "
                 "„det(A + B) = det A + det B” po prostu nie istnieje — wyznacznik NIE JEST "
                 "LINIOWY względem dodawania macierzy (nie jest addytywny). Jest natomiast "
                 "multiplikatywny: det(A·B) = det A · det B, i jednorodny względem MNOŻENIA PRZEZ "
                 "SKALAR, ale tylko w jednym wierszu lub jednej kolumnie: det(kA) = k^n · det A "
                 "dla macierzy n×n, bo skalar mnoży wszystkie n wierszy. Dla n = 2 i k = 2 daje "
                 "to 4, a nie 2. Stąd bierze się złudzenie: „mnożenie przez skalar jest liniowe, "
                 "więc dodawanie też” — a to dwie różne operacje. Wyznacznik jest funkcją "
                 "wieloliniową (liniową po każdym wierszu OSOBNO, przy ustalonych pozostałych), "
                 "nie liniową po całej macierzy. Kontrprzykład z I + (−I) = 0: det(I) + det(−I) "
                 "= 1 + 1 = 2, a det(0) = 0."
             ),
             expect="det(A+B) = 4, reguła addytywności nie istnieje; liniowy jest mnożnik skalara: "
                    "det(kA) = k^n det A.")
]


def fill() -> None:
    register(_T)
