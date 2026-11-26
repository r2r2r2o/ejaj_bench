"""vb-u-linq-odroczone — VB.NET: odroczone wykonanie LINQ

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-u-linq-odroczone", domain="vbnet", tags=["statyczna"], difficulty=5,
             title="VB.NET: odroczone wykonanie LINQ",
             prompt=(
                 "Zapytanie zwraca za każdym razem inne wyniki, choć programista nie zmienił danych "
                 "w swoim mniemaniu. Wyjaśnij mechanizm i konsekwencje."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["odroczon", "deferred", "leniw"],
                 ["enumeracj", "iteracj", "foreach"],
                 ["tolist", "toarray", "materializacj"],
                 ["domknięc", "closure", "przechwyt"],
                 ["modyfikacj", "wielokrotn"],
                 ["ienumerable", "zapytani"],
             ]),
             solution=(
                 "Zapytanie LINQ jest ODROCZONE: deklaracja buduje tylko plan, a wykonanie następuje "
                 "przy ENUMERACJI (pierwsze `For Each`, `Count`, `ToList`). Jeśli więc źródło "
                 "zmieni się między iteracjami — także przez DOMKNIĘCIE przechwytujące zmienną "
                 "modyfikowaną w pętli — każde przejście da inny wynik. Konsekwencje: kosztowna "
                 "operacja wykonuje się WIELOKROTNIE, a wynik może być niespójny. Rozwiązanie: "
                 "MATERIALIZACJA przez `ToList`/`ToArray` w miejscu, gdzie chcesz migawkę. Typ "
                 "wyniku to `IEnumerable`, który właśnie tę właściwość koduje w sygnaturze."
             ),
             expect="Deferred execution przy enumeracji; ToList robi migawkę; domknięcia pułapką.")
]


def fill() -> None:
    register(_T)
