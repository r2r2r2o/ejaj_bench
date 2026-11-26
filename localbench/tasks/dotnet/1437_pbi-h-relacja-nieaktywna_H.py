"""pbi-h-relacja-nieaktywna — Power BI: filtr nie dociera do drugiej tabeli

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-h-relacja-nieaktywna", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: filtr nie dociera do drugiej tabeli",
             prompt=(
                 "Dwie tabele są powiązane dwiema drogami; filtr działa tylko jedną z nich, a "
                 "druga pozostaje bez zmian. Wyjaśnij, jak działa kierunek filtrowania i jak "
                 "obsłużyć drugą drogę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kierunek", "jednokierunk", "dwukierunk", "strzałk", "strzalk", "propagacj", "przepływ"],
                 ["aktywn", "nieaktywn", "nieaktywna", "podstawow", "drugorzędn", "drugorzedn", "relacj"],
                 ["userelationship", "use relationship", "włącz", "wlacz", "aktywuj", "wskazanie relacji"],
                 ["miar", "formuł", "formul", "obliczen", "zależn", "zalezn"],
             ]),
             solution=(
                 "Filtry płyną po RELACJACH zgodnie z KIERUNKIEM: jednokierunkowy idzie od "
                 "strony „jeden” do „wiele”, dwukierunkowy w obie strony. Gdy między tabelami są "
                 "DWIE drogi, jedna jest AKTYWNA (domyślna), a druga NIEAKTYWNA — filtry nią nie "
                 "płyną, dopóki nie zostanie użyta jawnie w formule, wskazaniem relacji w "
                 "obliczeniu MIARY. Rozwiązania: (1) miara, która przy konkretnym pytaniu "
                 "AKTYWUJE drugą relację; (2) przebudowa modelu, żeby została jedna droga (np. "
                 "wspólna tabela dat albo tabela pośrednicząca) — zwykle lepsze, bo model z "
                 "wieloma drogami bywa niejednoznaczny; (3) dwukierunkowy kierunek tylko tam, "
                 "gdzie naprawdę potrzebny, bo wprowadza niejednoznaczności i spadek wydajności."
             ),
             expect="Kierunek filtrowania i relacja nieaktywna; aktywować w mierze albo uprościć model do jednej drogi.")
]


def fill() -> None:
    register(_T)
