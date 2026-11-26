"""logo-h-prostokat-procedura — Logo: procedura z dwoma parametrami

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-h-prostokat-procedura", domain="logo", difficulty=3, tags=["edge", "statyczna"],
             title="Logo: procedura z dwoma parametrami",
             prompt=(
                 "Zdefiniuj procedurę `prostokat :a :b`, która rysuje prostokąt o bokach :a i :b "
                 "i kończy w punkcie startu. Zwróć kod w ```logo."
             ),
             max_tokens=450,
             evaluator=must_have([
                 ["to prostokat :a :b", "to prostokat :a :b"],
                 ["repeat 2", "2 ["],
                 ["fd :a", "forward :a"],
                 ["rt 90", "right 90"],
                 ["fd :b", "forward :b"],
             ]),
             solution=(
                 "to prostokat :a :b\n"
                 "  repeat 2 [fd :a rt 90 fd :b rt 90]\n"
                 "end\n\n"
                 "prostokat 120 60"
             ),
             expect="repeat 2 [fd :a rt 90 fd :b rt 90].")
]


def fill() -> None:
    register(_T)
