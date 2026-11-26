"""csv-h-separator-locale — CSV: separator a locale Excela (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-h-separator-locale", domain="csv", difficulty=3, tags=["edge", "statyczna"],
             title="CSV: separator a locale Excela (hard)",
             prompt=(
                 "Ten sam eksport z systemu wygląda inaczej na dwóch stanowiskach: u jednego "
                 "kolumny rozdziela przecinek, u drugiego średnik, a liczby mają inny separator "
                 "dziesiętny. Jak rozpoznać format i jak czytać bezpiecznie?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["średnik", "srednik", "delimiter", "separator"],
                 ["locale", "ustawien regionalnych", "ustawieniach regionalnych", "excel", "windows"],
                 ["csv.sniffer", "sniffer", "wykry", "wykryw", "wykryj", "detekcj"],
                 ["decimal", "przecinek dziesiętny", "kropka dziesiętna", "sep=',',", "sep=\";\"",
                  "parametr separator"],
             ]),
             solution=(
                 "Excel w locale z przecinkiem dziesiętnym zapisuje CSV ze średnikiem jako "
                 "separatorem kolumn (inaczej przecinek rozjechałby kolumny). Format zależy więc "
                 "od locale zapisującego. Rozpoznanie: `csv.Sniffer` albo sprawdzenie pierwszej "
                 "linii. Bezpieczne czytanie: podać jawnie `delimiter` oraz `decimal`, zamiast "
                 "polegać na domyślnych ustawieniach."
             ),
             expect="Średnik zamiast przecinka wynika z locale; podaj delimiter i decimal jawnie.")
]


def fill() -> None:
    register(_T)
