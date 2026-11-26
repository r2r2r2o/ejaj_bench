"""ef-h-zmiana-sledzenia — EF Core: encja poza kontekstem a Update (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ef-h-zmiana-sledzenia', domain='entityframework', difficulty=3, tags=["edge", "statyczna"],
             title='EF Core: encja poza kontekstem a Update (H)',
             prompt='Encja wczytana w innym kontekście i przekazana do Update nadpisuje wszystkie kolumny, także te niezmienione. Jak temu zapobiec?',
             max_tokens=900,
             evaluator=must_have([
                 ['db set.update', 'db_set_update', 'oznacza całą encję', 'oznacza cala encje', 'lost update'],
                 ['sledz', 'śledz', 'track'],
                 ['attach', 'stan', 'modified', 'unchanged'],
                 ['ismodified', 'konkretn', 'wlasciwosci', 'właściwości', 'entry('],
             ]),
             solution='DbSet.Update oznacza CAŁĄ encję jako Modified (albo dodaje, jeśli nie ma klucza), więc UPDATE obejmuje WSZYSTKIE kolumny — także te, których nikt nie zmienił. Jeśli encja pochodzi z innego kontekstu (albo z żądania HTTP), jej wartości mogą być nieaktualne i NADPISZĄ cudze zmiany (klasyczny „lost update”). Rozwiązania: (1) wczytaj encję w TYM kontekście i zmień tylko potrzebne właściwości — EF wyśle UPDATE tylko zmienionych kolumn; (2) Attach + jawne ustawienie stanu: entry.Property(x => x.Nazwa).IsModified = true, reszta zostaje Unchanged; (3) przy współbieżności dodaj token współbieżności ([Timestamp]/rowversion) — UPDATE z warunkiem na wersję zgłosi konflikt zamiast nadpisać. Uwaga na AsNoTracking przy odczycie: encja nie jest śledzona, więc późniejszy Update na niej to właśnie ten przypadek.',
             expect='Update oznacza CAŁĄ encję jako Modified i nadpisuje wszystkie kolumny (lost update). Rozwiązanie: wczytaj w kontekście i zmień właściwości, albo Attach + IsModified na wybranych, plus token współbieżności.')
]


def fill() -> None:
    register(_T)
