"""vec-v-sinus-pole — Wektory: pole z sinusa (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-v-sinus-pole", domain="wektory", difficulty=4, tags=["statyczna"],
             title="Wektory: pole z sinusa (very hard)",
             prompt=(
                 "Dlaczego pole równoległoboku to |a×b|, a nie a·b? Wyjaśnij oba wzory geometrycznie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sinus", "sin", "sinusem"],
                 ["cosinus", "cos", "równoległ", "rownolegl", "rzut"],
                 ["wysokość", "wysokosc", "podstawa", "base", "height"],
                 ["prostopadł", "prostopadl", "składowa prostopadła", "skladowa prostopadla"],
                 ["znika", "zero", "dla równoległych", "dla rownoleglych", "nie ma pola"],
             ]),
             solution=(
                 "Iloczyn wektorowy ma wartość |a||b|·SINUS(kąta), czyli PODSTAWA razy WYSOKOŚĆ "
                 "— dokładnie pole równoległoboku. Iloczyn skalarny daje |a||b|·COSINUS, a to "
                 "miara RZUTU (składowej równoległej), nie pola. Geometrycznie: pole zależy od "
                 "SKŁADOWEJ PROSTOPADŁEJ. Dla wektorów RÓWNOLEGŁYCH sinus jest zerem, więc "
                 "iloczyn wektorowy też jest zerem — i pole faktycznie ZNIKA."
             ),
             expect="|a×b| = |a||b|sin = podstawa × wysokość; a·b daje rzut, nie pole.")
]


def fill() -> None:
    register(_T)
