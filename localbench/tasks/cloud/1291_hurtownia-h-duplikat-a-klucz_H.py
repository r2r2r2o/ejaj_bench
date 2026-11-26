"""hurtownia-h-duplikat-a-klucz — Hurtownia: klucz naturalny bez kolacji (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='hurtownia-h-duplikat-a-klucz', domain='hurtownia', difficulty=3, tags=["edge", "statyczna"],
             title='Hurtownia: klucz naturalny bez kolacji (H)',
             prompt='Ładowanie faktów kończy się duplikatami po ponownym uruchomieniu, choć klucz tabeli faktów jest unikalny. Jak to możliwe?',
             max_tokens=900,
             evaluator=must_have([
                 ['technicz', 'surrogat', 'zastępcz', 'zastepcz'],
                 ['zdarzen', 'biznesow', 'naturaln', 'zamówien', 'zamowien'],
                 ['identyfikator', 'klucz', 'id '],
                 ['idempotent', 'merge', 'upsert', 'unique', 'unikalnoś', 'unikalnos'],
             ]),
             solution=('Unikalne techniczne ID faktu może być generowane od nowa przy każdym '
                       'uruchomieniu. Różne ID mogą oznaczać to samo zdarzenie biznesowe. '
                       'Zdefiniuj ziarno oraz stabilny klucz biznesowy zdarzenia, a następnie '
                       'wymuś unikalność na właściwym kluczu i idempotentny MERGE lub UPSERT. '
                       'Zmiany kluczy wymiarów są inną możliwą przyczyną, nie założeniem.'),
             expect='Techniczne ID nie gwarantuje unikalności zdarzenia; stabilny klucz biznesowy i idempotentne ładowanie.')
]


def fill() -> None:
    register(_T)
