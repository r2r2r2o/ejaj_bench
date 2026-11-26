"""sqlite-v-jeden-pisarz — SQLite: zapis blokuje wszystkich (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='sqlite-v-jeden-pisarz', domain='sqlite',
             difficulty=4,
             tags=[],
             title='SQLite: zapis blokuje wszystkich (V)',
             prompt='Aplikacja z wieloma wątkami dostaje błędy „baza zajęta”, choć czyta równolegle. Jak działa blokowanie w SQLite i co poprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['jeden pisarz', 'jednego pisarza', 'tylko jednego'],
                 ['wal', 'write-ahead'],
                 ['bazy zajętej', 'busy timeout', 'limit oczekiwania'],
                 ['kolejce', 'serializowan', 'jednym wątku', 'jednym watku'],
             ]),
             solution='SQLite dopuszcza wielu CZYTELNIKÓW, ale tylko JEDNEGO pisarza w danej chwili — zapis jest SERIALIZOWANY i blokuje bazę. Przy domyślnym trybie dziennikowym długi zapis blokuje też czytających, stąd błędy „baza zajęta”. Poprawki: włączyć tryb WAL, który pozwala czytać podczas zapisu, ustawić limit oczekiwania (busy timeout) zamiast natychmiastowego błędu oraz zbierać zapisy w JEDNYM wątku albo KOLEJCE, żeby nie konkurowały. Wydajność podnosi też grupowanie wielu zapisów w jednej transakcji. Zasada: SQLite jest świetny dla jednego pisarza i wielu czytelników; przy dużym współbieżnym zapisie potrzebny jest serwer bazodanowy.',
             expect='SQLite dopuszcza wielu CZYTELNIKÓW, ale tylko JEDNEGO pisarza w danej chwili — zapis jest SERIALIZOWANY i blokuje bazę.')
]


def fill() -> None:
    register(_T)
