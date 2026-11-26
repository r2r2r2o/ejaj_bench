"""csv-v-kodowanie-mixed — CSV: dwa kodowania w jednym pliku (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-v-kodowanie-mixed", domain="csv", difficulty=4, tags=["statyczna"],
             title="CSV: dwa kodowania w jednym pliku (very hard)",
             prompt=(
                 "Plik CSV powstał przez dopisywanie danych z dwóch systemów: pierwsza część jest "
                 "w UTF-8, druga w Windows-1250. Wczytanie całości jako UTF-8 wywala się w środku "
                 "pliku. Jak to naprawić i jak nie powtórzyć błędu?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["errors=", "errors='replace'", "errors='ignore'", "błędy kodowania", "bledy kodowania",
                  "zastępcz", "zastepcz"],
                 ["cp1250", "windows-1250", "1250"],
                 ["połow", "polow", "części", "czesci", "granicy", "w środku", "w srodku"],
                 ["detekcj", "wykry", "wykryj", "chardet", "charset-normalizer", "zgadni"],
                 ["jeden plik", "jedno kodowanie", "ujednolic", "konwersj", "przekodow"],
             ]),
             solution=(
                 "Nie da się zdekodować dwóch kodowań jednym `encoding` — trzeba znaleźć granicę "
                 "obu części i czytać je osobno, konwertując do UTF-8. Przy odczycie pomaga "
                 "`errors='replace'`, żeby nie wywalić się w połowie pliku, ale to tylko diagnoza, "
                 "nie poprawka. Docelowo: ujednolicić do jednego kodowania (cp1250 → UTF-8) i "
                 "wymusić je w systemie źródłowym; przy dużych plikach wykrywać kodowanie "
                 "(chardet/charset-normalizer) zamiast zgadywać."
             ),
             expect="Znaleźć granicę, czytać osobno, zdekodować cp1250, ujednolicić do UTF-8.")
]


def fill() -> None:
    register(_T)
