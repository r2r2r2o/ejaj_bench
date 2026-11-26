"""rest-u-idempotencja-put — REST: PUT wysłany dwa razy tworzy dwa zasoby (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rest-u-idempotencja-put', domain='rest',
             difficulty=5,
             tags=[],
             title='REST: PUT wysłany dwa razy tworzy dwa zasoby (U)',
             prompt='Klient ponawia żądanie po timeoucie i w systemie powstają dwa zasoby. Metoda to PUT, a nie POST. Co jest niezgodne ze specyfikacją i jak to naprawić po stronie serwera?',
             max_tokens=1100,
             evaluator=must_have([
                 ['idempotentn', 'idempotencj'],
                 ['klucz', 'identyfikator', 'adres', 'uri'],
                 ['post', 'tworzy now'],
                 ['ten sam', 'ponown', 'ponownie', 'nadpisz', 'zastąp'],
             ]),
             solution='PUT jest z definicji IDEMPOTENTNY: dwa identyczne żądania powinny dać TEN SAM stan końcowy, a nie dwa zasoby. Jeśli serwer tworzy nowy zasób przy każdym żądaniu, to zachowuje się jak POST i łamie kontrakt. Naprawa: adres żądania (URI) musi wskazywać KLUCZ zasobu — przy ponowieniu serwer ma NADPISAĆ istniejący zasób o tym kluczu (albo zwrócić 409 przy konflikcie wersji), a nie utworzyć drugi. Jeśli klient nie zna klucza przed utworzeniem, powinien wygenerować go lokalnie (UUID) i wysłać w adresie albo w nagłówku idempotencji. POST pozostaje dla operacji tworzących nowy zasób bez znanego adresu — tam duplikaty trzeba deduplikować kluczem idempotencji.')
]


def fill() -> None:
    register(_T)
