"""vec-u-objętość-tetraedru — Wektory: objętość czworościanu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-u-objętość-tetraedru", domain="wektory", difficulty=5, tags=["statyczna"],
             title="Wektory: objętość czworościanu (ultra hard)",
             prompt=(
                 "Jak policzyć objętość czworościanu rozpiętego na trzech wektorach z jednego "
                 "wierzchołka? Wyjaśnij związek z równoległościanem."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["1/6", "jedna szósta", "jednej szóstej", "szóst"],
                 ["1/3", "jedna trzecia", "trzecia"],
                 ["równoległościan", "rownolegloscian", "parallelepiped"],
                 ["iloczyn mieszany", "mieszany", "mieszanego"],
                 ["wyznacznik", "determinant"],
                 ["wartość bezwzględn", "wartosc bezwzgledn", "moduł", "modul"],
             ]),
             solution=(
                 "Objętość czworościanu to 1/6 WARTOŚCI BEZWZGLĘDNEJ ILOCZYNU MIESZANEGO trzech "
                 "wektorów: V = |a·(b×c)| / 6. Skąd: iloczyn mieszany daje objętość "
                 "RÓWNOLEGŁOŚCIANU, a czworościan ma objętość 1/3 graniastosłupa o tej samej "
                 "podstawie, co daje 1/6. Geometrycznie iloczyn mieszany to WYZNACZNIK macierzy "
                 "z wektorów w kolumnach, więc trzeba wziąć MODUŁ, żeby objętość była dodatnia."
             ),
             expect="V = |a·(b×c)|/6 — szósta część równoległościanu; wyznacznik w module.")
]


def fill() -> None:
    register(_T)
