"""pl-v-szyk-zdania — Polski: szyk a znaczenie (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-v-szyk-zdania", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: szyk a znaczenie (very hard)",
             prompt=(
                 "„Ala kocha Piotra” i „Piotra kocha Ala” znaczą coś innego? Wyjaśnij, jak szyk "
                 "wpływa na znaczenie w polszczyźnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["szyk", "kolejność", "kolejnosc", "ordering"],
                 ["przypadek", "końcówk", "koncowk", "fleksj", "odmian"],
                 ["temat", "rema", "nacisk", "akcent", "emfaz"],
                 ["na końcu", "na koncu", "koniec zdania", "wynika z"],
                 ["nie zmienia znaczenia", "to samo znaczenie", "znaczenie podstawowe", "sens ten sam"],
             ]),
             solution=(
                 "W polszczyźnie FUNKCJĘ zdania wyznacza PRZYPADEK (KOŃCÓWKA fleksyjna), a nie "
                 "kolejność — dlatego oba zdania znaczą to samo: Ala kocha Piotra. Różni je SZYK, "
                 "czyli nacisk: to, co stoi NA KOŃCU, jest REMATEM i niesie nową informację "
                 "(„Piotra kocha Ala” podkreśla, kogo kocha Ala… a właściwie kto kocha Piotra). "
                 "Szyk nie zmienia znaczenia podstawowego, ale przesuwa AKCENT i może zmieniać "
                 "odczytanie w kontekście."
             ),
             expect="Znaczenie z przypadków, nie z szyku; szyk przesuwa remat i akcent.")
]


def fill() -> None:
    register(_T)
