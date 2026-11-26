"""olap-v-windows-vs-groupby — OLAP: okno a GROUP BY (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-v-windows-vs-groupby", domain="olap", difficulty=4, tags=["statyczna"],
             title="OLAP: okno a GROUP BY (very hard)",
             prompt=(
                 "Masz tabelę sprzedaży i chcesz w jednym zapytaniu pokazać kwotę każdej transakcji "
                 "oraz jej procentowy wkład w kategorię. Wyjaśnij, dlaczego klasyczne grupowanie "
                 "tego nie załatwi i jakiej konstrukcji SQL użyć."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ['zwija', 'redukuje', 'redukcj', 'traci szczegół', 'traci szczegol'],
                 ['zachowuje', 'nie ginie', 'każdy wiersz', 'kazdy wiersz', 'wiersz po wierszu'],
                 ['over (', 'over(', 'partition by', 'funkcja okna'],
                 ['udział', 'udzial', 'procent', 'ratio', 'stosunek'],
                 ['mianownik', 'suma kategorii', 'sumę kategorii', 'suma grupy'],
             ]),
             solution=(
                 "`GROUP BY` redukuje, czyli zwija wiersze do jednego na grupę, więc ginie szczegół transakcji. "
                 "Funkcja okna `SUM(...) OVER (PARTITION BY kategoria)` liczy sumę grupy, ale "
                 "ZACHOWUJE każdy wiersz — dzięki temu w tym samym zapytaniu mamy kwotę wiersza "
                 "i sumę kategorii, więc udział = kwota / suma. Okno nie zwija wyniku."
             ),
             expect="Okno zachowuje wiersze, GROUP BY zwija; udział = kwota / SUM() OVER (PARTITION BY).")
]


def fill() -> None:
    register(_T)
