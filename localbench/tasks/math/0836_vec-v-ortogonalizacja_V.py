"""vec-v-ortogonalizacja — Wektory: ortogonalizacja Grama-Schmidta (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-v-ortogonalizacja", domain="wektory", difficulty=4, tags=["statyczna"],
             title="Wektory: ortogonalizacja Grama-Schmidta (very hard)",
             prompt=(
                 'Masz dwa liniowo niezależne wektory, ale chcesz bazę ortogonalną. Opisz metodę i wyjaśnij, dlaczego odejmujemy rzut.'
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ['gram', 'schmidt', 'ortogonalizacj'],
                 ['odejmujemy', 'odjąć', 'usuwamy'],
                 ['składową', 'skladowa', 'równoległ'],
                 ['prostopadł', 'prostopadl'],
                 ['liniowo niezależn', 'liniowo niezalezn', 'niezerow'],
             ]),
             solution=(
                 "To ORTOGONALIZACJA Grama-Schmidta: bierzemy pierwszy wektor bez zmian, a od "
                 "drugiego ODEJMUJEMY jego RZUT na pierwszy. Dzięki temu usuwamy SKŁADOWĄ "
                 "równoległą i zostaje część PROSTOPADŁA. Wzór: u2 = v2 − (v2·u1 / u1·u1)·u1. "
                 "Wymóg: wektory muszą być LINIOWO NIEZALEŻNE (i NIEZEROWE), inaczej dostaniemy "
                 "zero."
             ),
             expect="Gram-Schmidt: u2 = v2 − rzut na u1, bo odejmujemy składową równoległą.")
]


def fill() -> None:
    register(_T)
