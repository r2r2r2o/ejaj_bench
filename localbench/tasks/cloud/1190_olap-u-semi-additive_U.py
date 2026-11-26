"""olap-u-semi-additive — OLAP: miary semi-additive (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-u-semi-additive", domain="olap", difficulty=5, tags=["statyczna"],
             title="OLAP: miary semi-additive (ultra hard)",
             prompt=(
                 "Masz tabelę faktów dzienną ze stanem magazynu (`stan`). Chcesz raport: "
                 "stan na koniec każdego miesiąca i średni stan w kwartale.\n"
                 "a) Dlaczego `SUM(stan)` za miesiąc jest bezsensowne?\n"
                 "b) Jak nazywa się taka miara i jak ją agregować w czasie?\n"
                 "c) Zapisz logikę SQL wyboru właściwego dnia miesiąca.\n"
                 "d) Czym różni się to od miary w pełni addytywnej?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["semi-additive", "póładatywn", "poladdatyw", "częściowo addytywn", "semmi", "nie jest w pełni"],
                 ["ostatni dzień", "koniec miesiąca", "max(data)", "ostatni stan"],
                 ["średnia", "avg", "uśrednij"],
                 ["po produkcie", "po magazynie", "po wymiarze", "w poprzek", "po wymiarach"],
                 ["suma", "addytywn", "kwota", "sprzedaż", "sprzedaz"],
                 ["nie sumuje", "nie można sumować", "nie mozna sumowac", "podwójne liczenie", "bezsensow", "bez znaczenia"],
             ]),
             solution=(
                 'a) Stan magazynu to liczba „na dany moment” — zsumowanie 30 dni daje '
                 'liczbę bez znaczenia (suma stanów, nie stan).\n'
                 'b) Miara semi-addytywna (semi-additive): można ją sumować po wymiarach (produkt, magazyn), '
                 'ale NIE po czasie. W czasie: bierzemy ostatnią wartość (koniec miesiąca) '
                 'i średnią z tych wartości za kwartał.\n'
                 'c) `WHERE data = (SELECT MAX(data) ... GROUP BY produkt, magazyn, miesiąc)` '
                 'lub `LAST_VALUE` w oknie / `QUALIFY ROW_NUMBER() OVER (PARTITION BY ... '
                 'ORDER BY data DESC) = 1`.\n'
                 'd) Miara w pełni addytywna (kwota sprzedaży) sumuje się po WSZYSTKICH '
                 'wymiarach, łącznie z czasem — dlatego `SUM(kwota)` za rok ma sens.'
             ),
             expect="Semi-additive: suma po wymiarach, ostatnia wartość po czasie; kontrast z addytywną.")
]


def fill() -> None:
    register(_T)
