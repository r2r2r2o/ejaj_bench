"""nhibernate-h-sesja-a-lazy — NHibernate: sesja a leniwe ładowanie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='nhibernate-h-sesja-a-lazy', domain='nhibernate', difficulty=3, tags=["edge", "statyczna"],
             title='NHibernate: sesja a leniwe ładowanie (H)',
             prompt='Po zamknięciu sesji odczyt właściwości nawigacyjnej rzuca LazyInitializationException. Jakie są przyczyny i jak to rozwiązać bez wyłączania leniwości globalnie?',
             max_tokens=900,
             evaluator=must_have([
                 ['lazyinitializationexception', 'wymaga otwartej sesji', 'otwartej transakcji'],
                 ['zostały już zamknięte', 'zostały juz zamkniete'],
                 ['hibernate.initialize', 'pobierz dane eager', 'eager w miejscu'],
                 ['dto', 'projekcj', 'select new', 'transakcj'],
             ]),
             solution='Leniwe ładowanie wymaga OTWARTEJ sesji: kolekcja jest ładowana dopiero przy pierwszym odwołaniu, a jeśli sesja (i transakcja) zostały już zamknięte, NHibernate nie ma jak wysłać zapytania — stąd LazyInitializationException. Rozwiązania bez globalnego wyłączania leniwości: (1) pobierz dane EAGER w miejscu, gdzie sesja jest otwarta — `Fetch`/`Join` w zapytaniu albo `Hibernate.Initialize(kolekcja)`; (2) użyj PROJEKCJI do DTO (`Select new`) — wtedy pobierasz dokładnie potrzebne kolumny i żadna kolekcja nie musi być ładowana; (3) obejmij pracę TRANSKAKCJĄ (wzorzec „sesja na żądanie” z transakcją wokół całej operacji) i zwracaj DTO, nie encje. Antywzorce: wyłączanie leniwości globalnie (spowalnia wszystko i ładuje niepotrzebne dane) oraz `OpenSession` na czas wyświetlania widoku (trzyma połączenie i ukrywa problem N+1).',
             expect='Leniwe ładowanie potrzebuje OTWARTEJ sesji; po jej zamknięciu nie ma jak dociągnąć kolekcji. Rozwiązania: Fetch/Join lub Hibernate.Initialize, projekcja do DTO, transakcja obejmująca operację.')
]


def fill() -> None:
    register(_T)
