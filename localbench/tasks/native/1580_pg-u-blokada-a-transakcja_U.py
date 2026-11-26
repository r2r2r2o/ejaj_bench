"""pg-u-blokada-a-transakcja — PostgreSQL: zapytanie czeka i blokuje innych (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='pg-u-blokada-a-transakcja', domain='postgres',
             difficulty=5,
             tags=[],
             title='PostgreSQL: zapytanie czeka i blokuje innych (U)',
             prompt='Jedno zapytanie wisi, a kolejne operacje na tej samej tabeli czekają. Jak ustalić, kto blokuje i co zrobić, żeby nie zabić złej sesji?',
             max_tokens=1100,
             evaluator=must_have([
                 ['pg_locks', 'blokady', 'łańcuch blokad', 'lancuch blokad'],
                 ['oczekującą', 'oczekujaca', 'wisi', 'identyfikator procesu'],
                 ['idle in transaction', 'porzucona', 'bezczynności', 'bezczynnosci'],
                 ['anulować zapytanie', 'anulowac zapytanie', 'pierwszą z brzegu'],
             ]),
             solution='Trzeba ustalić łańcuch BLOKAD: zapytać o BLOKADY i sesje oczekujące, a potem powiązać oczekującą SESJĘ z tą, która trzyma blokadę — w praktyce przez identyfikator PROCESU i widoki systemowe. Częsta przyczyna to TRANSKAKCJA otwarta i porzucona (stan bezczynności w transakcji), która trzyma blokadę bez końca. Po ustaleniu: zakończyć właściwą sesję (anulować zapytanie albo ROLLBACK), a nie pierwszą z brzegu — zabicie złej może przerwać poprawną operację. Dodatkowo ustawić limity czasu dla bezczynnych transakcji. Zasada: najpierw zdiagnozować łańcuch, potem przerywać; „restart bazy” to ostateczność.')
]


def fill() -> None:
    register(_T)
