"""olap-h-dimension-degenerate — OLAP: wymiar zdegenerowany (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-h-dimension-degenerate", domain="olap", difficulty=3, tags=["edge", "statyczna"],
             title="OLAP: wymiar zdegenerowany (hard)",
             prompt=(
                 "W tabeli faktów jest kolumna `numer_zamowienia`, której nie ma w żadnym wymiarze. "
                 "Jak to się nazywa i czy to błąd?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['zdegenerowan', 'degenerate'],
                 ['w tabeli faktów', 'w tabeli faktow', 'klucz transakcji w fakcie', 'numer w fakcie'],
                 ['nie jest błędem', 'nie jest bledem', 'poprawna praktyka', 'poprawną praktyką', 'normalne'],
                 ['brak atrybutów', 'brak atrybutow', 'bez atrybutów', 'bez atrybutow', 'tylko klucz'],
             ]),
             solution=(
                 "To wymiar zdegenerowany (degenerate dimension): klucz biznesowy transakcji trzymany "
                 "bezpośrednio w tabeli faktów, bez osobnej tabeli wymiaru. To nie jest błąd: "
                 "poprawna praktyka, bo to wymiar bez atrybutów: brak atrybutów poza numerem. "
                 "Osobna tabela dodałaby join bez korzyści."
             ),
             expect="Wymiar zdegenerowany — poprawna praktyka, bo brak atrybutów poza kluczem.")
]


def fill() -> None:
    register(_T)
