"""instr-u-lancuch-przeksztalcen — Instrukcje: łańcuch przekształceń tekstu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="instr-u-lancuch-przeksztalcen", domain="instrukcje", difficulty=5, tags=["statyczna"],
             title="Instrukcje: łańcuch przekształceń tekstu (ultra hard)",
             prompt=(
                 "Weź słowo PROGRAMOWANIE. Usuń wszystkie litery A i O. Odwróć wynik. Podaj "
                 "pierwszą i ostatnią literę. Wykonaj krok po kroku."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['prgrmwnie', 'po usunieciu', 'bez a i o', 'usuwa a i o'],
                 ['einwmrgrp', 'odwrocony', 'odwrocenie', 'reverse'],
                 ['pierwsza litera to e', 'zaczyna sie na e', 'na poczatku e'],
                 ['ostatnia litera to p', 'konczy sie na p', 'na koncu p'],
                 ['najczestszy blad', 'odwrocenie przed', 'pominiecie przeksztalcenia'],
             ]),
             solution=(
                 "Krok pierwszy: słowo PROGRAMOWANIE. Krok drugi: po USUNIĘCIU liter A i O "
                 "zostaje „PRGRMWNIE” (P-R-G-R-M-W-N-I-E, bez A i O). Krok trzeci: ODWRÓCENIE "
                 "daje „EINWMRGRP”. Krok czwarty: PIERWSZA litera to E (odwrócenie sprawia, że "
                 "dawne ostatnie E staje się pierwsze), a ostatnia litera to P. Najczęstszy błąd: "
                 "odwrócenie przed usunięciem albo pominięcie jednego z przekształceń."
             ),
             expect="PROGRAMOWANIE → PRGRMWNIE → EINWMRGRP → pierwsza E, ostatnia P.")
]


def fill() -> None:
    register(_T)
