"""orm-v-n-plus-jeden — ORM: N+1 zapytań przy leniwym ładowaniu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='orm-v-n-plus-jeden', domain='orm',
             difficulty=4,
             tags=['statyczna'],
             title='ORM: N+1 zapytań przy leniwym ładowaniu (V)',
             prompt='Lista zamiast jednego zapytania wywołuje setki zapytań do bazy i strona ładuje się kilka sekund. Kod wygląda niewinnie. Co się dzieje i jak to naprawić bez wyłączania ORM-a?',
             max_tokens=950,
             evaluator=must_have([
                 ['n+1', 'n + 1', 'sto zapytań', 'setki zapytań', 'setki zapytan'],
                 ['leniw', 'lazy'],
                 ['join', 'eager', 'fetch', 'include', 'podczyt'],
                 ['jedno', 'jednym zapytaniu', 'zbiorcz', 'wsadow'],
             ]),
             solution='To klasyczny problem N+1: pętla po liście rekordów odwołuje się do LENIWEJ kolekcji, więc każdy element generuje OSOBNE zapytanie — jedno na listę plus N na szczegóły. Kod wygląda niewinnie, bo dostęp do właściwości nie sygnalizuje zapytania. Naprawa: PODCZYTAĆ dane z góry (eager/fetch/include) tak, by całość powstała w JEDNYM zapytaniu z JOIN-em, albo pobrać szczegóły ZBIORCZO jednym zapytaniem po kluczach z listy. Druga droga: projekcja do DTO z dokładnie potrzebnymi polami — wtedy nie ma czego doczytywać. Diagnostyka: licznik zapytań na żądanie; jeśli rośnie liniowo z liczbą elementów, to N+1.',
             expect='To klasyczny problem N+1: pętla po liście rekordów odwołuje się do LENIWEJ kolekcji, więc każdy element generuje OSOBNE zapytanie — jedno na listę plus N na szczegóły.')
]


def fill() -> None:
    register(_T)
