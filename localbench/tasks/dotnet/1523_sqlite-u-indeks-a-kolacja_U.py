"""sqlite-u-indeks-a-kolacja — SQLite: indeks istnieje, a zapytanie go nie używa (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='sqlite-u-indeks-a-kolacja', domain='sqlite',
             difficulty=5,
             tags=[],
             title='SQLite: indeks istnieje, a zapytanie go nie używa (U)',
             prompt='Kolumna ma indeks, a zapytanie z porównaniem tekstu nadal skanuje całą tabelę. Co sprawdzić i dlaczego indeks bywa pomijany?',
             max_tokens=1100,
             evaluator=must_have([
                 ['kolacj', 'collate', 'nocase'],
                 ['typ', 'afinit', 'affinity', 'tekst', 'text'],
                 ['plan', 'explain', 'zapytania'],
                 ['wielkoś', 'wielkosc', 'case', 'wielo'],
             ]),
             solution='Sprawdź kolację, typ i afinitet oraz wyrażenia na kolumnie: COLLATE NOCASE lub funkcja mogą wymagać odpowiednio zdefiniowanego indeksu. Obejrzyj EXPLAIN QUERY PLAN: SCAN oznacza pełne skanowanie, ale SCAN USING COVERING INDEX może skanować cały indeks; SEARCH oznacza ograniczenie odwiedzanego zakresu. Sprawdzaj USING INDEX oraz predykaty, nie wyciągaj wniosku o braku indeksu z samego SCAN. Plan zależy też od kosztów i selektywności, więc dopasowany indeks nie gwarantuje wyboru. Testuj wielkość liter i dopasowanie kolacji.')
]


def fill() -> None:
    register(_T)
