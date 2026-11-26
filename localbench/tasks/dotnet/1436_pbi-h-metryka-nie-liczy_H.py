"""pbi-h-metryka-nie-liczy — Power BI: miara pokazuje sumę zamiast wartości dla wiersza

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-h-metryka-nie-liczy", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: miara pokazuje sumę zamiast wartości dla wiersza",
             prompt=(
                 "W tabeli miara pokazuje tę samą liczbę w każdym wierszu, choć oczekiwano "
                 "wartości zależnej od wiersza. Wyjaśnij, na czym polega różnica między dwoma "
                 "sposobami liczenia i jak uzyskać wartość dla wiersza."
             ),
             max_tokens=600,
             # F0519: ta sama suma w wierszach to zwykle brak ŚCIEŻKI FILTRA
             # (rozłączna tabela) — SUMX po tej samej tabeli jej nie tworzy.
             evaluator=reject_specific_claim(must_have([
                 ["kolumn", "obliczan", "kontekst wiersza", "poziomie wiersza", "zmaterializowan"],
                 ["kontekst filtru", "kontekst filtrow", "kontekstem filtru", "kontekście filtr",
                  "kontekstu filtr", "agregacj", "odpowiedź", "odpowiedz", "chwili zapytania"],
                 ["relacj", "rozłączn", "rozlaczn", "grupowani", "podział wierszy", "podzial wierszy",
                  "ścieżk", "sciezk", "nie dociera", "brak powiązania", "brak powiazania"],
             ]), ["sumx tworzy", "sumx utworzy", "sumx naprawi", "sumx naprawia",
                   "sumx zastąpi", "sumx zastepuje", "iterator tworzy relacj",
                   "iterator naprawia", "sumx wystarczy", "wystarczy przepisać",
                   "wystarczy przepisac", "naprawi wynik", "rozwiąże problem",
                   "rozwiaze problem"]),
             solution=(
                 "KOLUMNA OBLICZANA liczy się raz, na POZIOMIE WIERSZA, podczas odświeżania — "
                 "widzi tylko bieżący wiersz. MIARA liczy się w chwili zapytania w KONTEKŚCIE "
                 "FILTRÓW, czyli dla całej grupy wierszy wskazanej przez wizualizację; w tabeli "
                 "bez podziału kontekst obejmuje całą tabelę, więc w każdym wierszu pojawia się "
                 "ta sama suma. Gdy wiersze wizualizacji pochodzą z tabeli ROZŁĄCZNEJ (brak "
                 "RELACJI), filtr nie dociera i nie ma ŚCIEŻKI FILTRA — przepisanie SUM na SUMX "
                 "po tej samej tabeli NIC nie daje, bo iterator liczy tylko wiersze, które "
                 "dostał. Diagnoza: sprawdzić grupowanie, RELACJE i nadpisania filtra w mierze; "
                 "SUMX ma sens dopiero, gdy wyrażenie jest naprawdę wierszowe."
             ),
             expect="Kolumna liczy na poziomie wiersza, miara w kontekście filtrów; iterator albo kolumna dla wartości wierszowej.")
]


def fill() -> None:
    register(_T)
