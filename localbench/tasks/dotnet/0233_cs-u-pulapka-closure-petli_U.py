"""cs-u-pulapka-closure-petli — C#: domknięcia w pętli i `foreach` (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-u-pulapka-closure-petli", domain="csharp", difficulty=5, tags=["statyczna"],
             title="C#: domknięcia w pętli i `foreach` (ultra hard)",
             prompt=(
                 "W pętli rejestrujesz 5 handlerów; wszystkie reagują na ostatnią wartość. Opisz "
                 "mechanizm, różnicę między `for` i `foreach` oraz poprawki."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ['domknięc', 'domkniec', 'closure', 'przechwytuje', 'przechwytuj'],
                 ['jedna zmienna', 'ta sama zmienna', 'wspóln', 'wspoln'],
                 ['nowa zmienna w kazdej iteracji', 'nowa zmienna w każdej iteracji', 'osobna kopia', 'osobna zmienna'],
                 ['jedna na całą pętlę', 'jedna na cala petle', 'jedna na całą petle', 'wspólny iterator'],
                 ['kopia lokaln', 'kopia lokalna', 'int copy', 'przypisz do zmiennej'],
                 ['wartość końcowa', 'wartosc koncowa', 'po pętli', 'po petli', 'rozmiarowi'],
             ]),
             solution='Wyrażenie lambda to DOMKNIĘCIE — PRZECHWYTUJE ZMIENNĄ, nie jej wartość. W `for` jest JEDNA ZMIENNA, czyli jedna na całą pętlę, więc wszystkie domknięcia widzą jej wartość końcową (po pętli iterator równa się rozmiarowi). W `foreach` od C# 5 każda iteracja dostaje nową zmienną w każdej iteracji, więc problem nie występuje. Poprawka dla `for`: zrobić kopię lokalną w ciele (`int copy = i;`) albo przejść na `foreach`.',
             expect="Closure przechwytuje zmienną; for ma jedną i (wartość końcowa), foreach nową.")
]


def fill() -> None:
    register(_T)
