"""olap-u-grupowanie-sets-macierz — OLAP: macierz rok × region jednym zapytaniem (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-u-grupowanie-sets-macierz", domain="olap", difficulty=5, tags=["statyczna"],
             title="OLAP: macierz rok × region jednym zapytaniem (ultra hard)",
             prompt=(
                 "Potrzebujesz macierzy: wiersze = region, kolumny = rok, plus wiersz i kolumna "
                 "„Razem”, oraz suma globalna. Zaproponuj rozwiązanie w SQL i omów koszt."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["grouping sets", "grouping sets", "rollup", "cube"],
                 ["case", "if(", "warunek", "pivot"],
                 ["sum(case", "sum(case when", "case when", "agregacj warunkow"],
                 ["razem", "total", "suma globaln", "grand total", "ogółem", "ogolem"],
                 ["null", "grouping(", "rozróżn", "rozrozn", "odróżni"],
                 ["skan", "koszt", "jeden przebieg", "jednym przejściu", "pełny", "pelny"],
             ]),
             solution=(
                 "Najprościej: `GROUP BY GROUPING SETS ((region, rok), (region), (rok), ())`, "
                 "a potem wartości rozłożyć na kolumny przez `SUM(CASE WHEN rok = ... THEN kwota END)` "
                 "(pivot warunkowy). Wiersz i kolumna „Razem” to właśnie dodatkowe zbiory grupowań, "
                 "a suma globalna to zestaw `()`. Trzeba odróżnić prawdziwy NULL od wiersza "
                 "podsumowania — służy do tego `GROUPING()`. Koszt: jeden skan tabeli (plus sortowanie/"
                 "hash), a nie cztery osobne zapytania."
             ),
             expect="GROUPING SETS + SUM(CASE…) pivot + GROUPING(); jeden skan zamiast czterech.")
]


def fill() -> None:
    register(_T)
