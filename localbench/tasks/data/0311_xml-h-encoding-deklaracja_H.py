"""xml-h-encoding-deklaracja — XML: deklaracja kodowania a rzeczywistość (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-h-encoding-deklaracja", domain="xml", difficulty=3, tags=["edge", "statyczna"],
             title="XML: deklaracja kodowania a rzeczywistość (hard)",
             prompt=(
                 "Plik XML deklaruje `encoding=\"ISO-8859-2\"`, ale jest zapisany w UTF-8. "
                 "Co się dzieje przy parsowaniu i jak to rozpoznać?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["deklaracj", "deklaracj", "prolog", "mowi", "mówi", "mowi", "nagłówek", "naglowek"],
                 ["parser", "parsow", "bibliotek", "lxml", "expat", "zauf"],
                 ["błęd", "blad", "błąd", "error", "niezgodn", "konflikt"],
                 ["znak", "ogonk", "ogonk", "krzak", "mojibake", "uszkodz"],
             ]),
             solution=(
                 "Parser ufa DEKLARACJI z prologu, nie zawartości pliku — zdekoduje bajty jako "
                 "ISO-8859-2, więc polskie znaki wyjdą jako krzaki albo pojawi się błąd "
                 "(nieprawidłowy bajt). Rozpoznanie: porównać deklarację z faktycznym kodowaniem "
                 "bajtów (np. sprawdzić BOM albo zdekodować oba sposoby). Poprawka: naprawić "
                 "deklarację albo przekodować plik — nigdy nie „łatać” przez podmianę znaków."
             ),
             expect="Parser ufa deklaracji → mojibake/błąd; trzeba zgodzić deklarację z bajtami.")
]


def fill() -> None:
    register(_T)
