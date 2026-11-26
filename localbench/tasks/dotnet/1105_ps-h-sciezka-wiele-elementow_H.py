"""ps-h-sciezka-wiele-elementow — PowerShell: polecenie dostaje listę zamiast jednej wartości

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-h-sciezka-wiele-elementow", domain="powershell", difficulty=3,
             tags=["edge", "statyczna"],
             title="PowerShell: polecenie dostaje listę zamiast jednej wartości",
             prompt=(
                 "Funkcja oczekuje jednej wartości, a dostaje kolekcję; raz działa poprawnie, raz "
                 "nie. Wyjaśnij, skąd bierze się ta różnica, i jak zabezpieczyć funkcję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["rozpakow", "rozpakowuje", "unroll", "pojedyncz", "jeden element", "kolekcj"],
                 ["jeden wynik", "wiele wyników", "liczb", "krotn"],
                 ["parametr", "typ", "deklaracj", "jaw", "tablic", "wymuś", "wymus"],
                 ["pust", "null", "brak wynik", "zwraca nic", "pusta", "zero element"],
             ]),
             solution=(
                 "Rura ROZPAKOWUJE kolekcje: wynik z JEDNYM elementem staje się pojedynczą "
                 "wartością, a z WIELOMA — tablicą. Dlatego zachowanie zależy od LICZBY "
                 "ELEMENTÓW: jeden wynik to wartość, wiele wyników to kolekcja. Funkcja, która raz dostaje obiekt, raz tablicę, działa różnie (a przy "
                 "ZERO wyników dostaje PUSTKĘ). Rozwiązanie: JAWNIE deklarować TYP PARAMETRU i "
                 "wymuszać tablicę, a w środku normalizować wejście — opakowywać w kolekcję i "
                 "obsługiwać przypadek BRAKU wyniku osobno. Ta sama pułapka dotyczy zwracania: "
                 "funkcja powinna jawnie zwracać tablicę (przecinek przed wynikiem), a nie "
                 "polegać na rozpakowaniu. Test: wywołać funkcję dla zera, jednego i wielu "
                 "elementów."
             ),
             expect="Rura rozpakowuje kolekcje: jeden element staje się wartością; wymusić typ tablicy i obsłużyć pusty wynik.")
]


def fill() -> None:
    register(_T)
