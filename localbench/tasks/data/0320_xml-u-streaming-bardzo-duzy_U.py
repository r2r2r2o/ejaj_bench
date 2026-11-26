"""xml-u-streaming-bardzo-duzy — XML: 5 GB plik i tylko 1 GB RAM (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-u-streaming-bardzo-duzy", domain="xml", difficulty=5, tags=["statyczna"],
             title="XML: 5 GB plik i tylko 1 GB RAM (ultra hard)",
             prompt=(
                 "Masz plik XML 5 GB i 1 GB RAM. Trzeba wyciągnąć rekordy i policzyć agregat. "
                 "Opisz podejście krok po kroku i wskaż, gdziełatwo o błąd."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["streaming", "strumieni", "iterparse", "sax", "stax", "pull"],
                 ["dom", "drzew", "tree", "cały dokument", "caly dokument", "nie wczyt"],
                 ["clear()", "usuń węzł", "usun wezol", "usun wezol", "element.clear", "zwalniaj"],
                 ["agregat", "suma", "licznik", "przyrostow"],
                 ["namespace", "przestrze", "przestrzen", "uri"],
                 ["błęd", "blad", "encoding", "kodowani", "entity", "pamię"],
             ]),
             solution=(
                 "Tylko parsowanie STRUMIENIOWE (SAX, `iterparse`, StAX) — drzewo DOM nie zmieści "
                 "się w pamięci. Krok po kroku: 1) czytać przyrostowo i po zamknięciu każdego "
                 "rekordu zwalniać węzeł (`elem.clear()`), inaczej pamięć rośnie mimo strumienia; "
                 "2) agregat liczyć przyrostowo (suma + licznik). Łatwe błędy: trzymanie referencji "
                 "do przetworzonych elementów, brak obsługi przestrzeni nazw (tagi z URI nie "
                 "dopasują się do nazw bez prefiksu), złe kodowanie w deklaracji oraz encje/XXE "
                 "włączone w parserze."
             ),
             expect="iterparse/SAX + clear() + agregat przyrostowy; uwaga na namespace i encoding.")
]


def fill() -> None:
    register(_T)
