"""pbi-h-kolumna-obliczana — Power BI: kolumna obliczana nie widzi danych z drugiej tabeli

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-h-kolumna-obliczana", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: kolumna obliczana nie widzi danych z drugiej tabeli",
             prompt=(
                 "Kolumna obliczana odwołuje się do wartości z powiązanej tabeli i zwraca wszędzie "
                 "to samo albo błąd. Wyjaśnij, dlaczego i jak uzyskać potrzebną wartość."
             ),
             max_tokens=600,
             # F0522: RELATED to odszukanie wiele-do-jednego z bieżącego wiersza
             # (kontekst wiersza), a zwykły filtr płynie jeden-do-wielu — osobne
             # mechanizmy. Stabilna agregacja bywa też kolumną.
             evaluator=reject_specific_claim(must_have([
                 ["wiele-do-jednego", "wiele do jednego", "many-to-one", "many to one",
                  "z faktu do wymiaru", "z wiersza faktu"],
                 ["kontekst wiersza", "poziomie wiersza", "bieżąc", "biezac", "ten sam wiersz"],
                 ["related", "lookup", "odszuk", "pobierz", "wyszukaj", "dopasuj", "klucz"],
                 ["jeden-do-wielu", "jeden do wielu", "one-to-many", "kierunek filt",
                  "filtr płynie", "filtr plynie", "propagacj"],
             ]), ["related wymaga", "related potrzebuje kierunku", "related tylko przy",
                   "related działa tylko w kierunku", "related dziala tylko w kierunku",
                   "tylko w kierunku zgodnym z relacją", "tylko w kierunku zgodnym z relacja"]),
             solution=(
                 "Kolumna obliczana liczy się w KONTEKŚCIE WIERSZA, czyli widzi tylko BIEŻĄCY "
                 "wiersz swojej tabeli. RELATED to ODSZUKANIE (lookup) WIELE-DO-JEDNEGO: z "
                 "bieżącego wiersza faktu pobiera wartość wymiaru po kluczu RELACJI — i jest "
                 "to mechanizm osobny od kierunku filtrowania: zwykły filtr płynie "
                 "JEDEN-DO-WIELU (od wymiaru do faktu), a RELATED patrzy pod prąd, z faktu "
                 "do wymiaru. Agregacja po wierszach potomnych bywa KOLUMNĄ (wynik stały, "
                 "przy odświeżeniu) albo MIARĄ (dynamiczna, w kontekście filtrów) — zależy, "
                 "czy wynik ma być zamrożony w czasie odświeżenia, czy reagować na filtry."
             ),
             expect="Kolumna liczy w kontekście wiersza; odszukanie po relacji, a agregacje wymagają miary.")
]


def fill() -> None:
    register(_T)
