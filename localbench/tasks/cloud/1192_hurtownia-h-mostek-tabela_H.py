"""hurtownia-h-mostek-tabela — Hurtownia: tabela mostkowa dla relacji wiele-do-wielu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-h-mostek-tabela", domain="hurtownia", difficulty=3, tags=["edge", "statyczna"],
             title="Hurtownia: tabela mostkowa dla relacji wiele-do-wielu (hard)",
             prompt=(
                 "Jeden klient ma wielu opiekunów, a jeden opiekun wielu klientów, i to z historią "
                 "przypisań. Jak zamodelować to w hurtowni i jak nie zdublować miar?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ['mostk', 'bridge', 'tabela pośredni', 'tabela posredni'],
                 ['mnoży wiersze', 'mnozy wiersze', 'zwielokrotn', 'mnożenie wierszy', 'mnozenie wierszy'],
                 ['waga', 'alokacj', 'udział', 'udzial', 'proporcj'],
                 ['zawyż', 'zawyzon', 'zawyzon', 'podwójne liczenie', 'podwojne liczenie'],
             ]),
             solution=(
                 "Relację wiele-do-wielu modeluje się tabelą mostkową (bridge) łączącą wymiary, "
                 "z historią przypisań. Kluczowy problem: dołączenie mostka mnoży wiersze faktu, "
                 "więc miary się zawyżają (podwójne liczenie). Rozwiązanie: w mostku trzymać "
                 "wagę/alokację (np. 1/n opiekunów) i nią mnożyć miarę, albo raportować "
                 "świadomie na poziomie mostka."
             ),
             expect="Tabela mostkowa + waga alokacji; inaczej miary zawyżone.")
]


def fill() -> None:
    register(_T)
