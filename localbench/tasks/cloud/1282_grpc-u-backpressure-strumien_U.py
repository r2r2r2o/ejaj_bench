"""grpc-u-backpressure-strumien — gRPC: strumień bez kontroli tempa (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.grpc_review import flow_eval

_T: list[Task] = [
    Task(key='grpc-u-backpressure-strumien', domain='grpc',
             difficulty=5,
             tags=['statyczna'],
             title='gRPC: strumień bez kontroli tempa (U)',
             prompt='Serwer wysyła strumień danych szybciej, niż klient je przetwarza, i pamięć rośnie. Kto kontroluje tempo w gRPC i co trzeba zrobić po obu stronach?',
             max_tokens=1100,
             evaluator=flow_eval(),
             solution='W gRPC domyślnie działa transportowa kontrola przepływu: gdy klient przestaje odbierać, po wyczerpaniu okien nadawca musi czekać na gotowość zapisu. Serwer powinien respektować write/await i ograniczać liczbę komunikatów w locie oraz własne kolejki. Klient powinien przetwarzać dane na bieżąco i ograniczać bufory; własne potwierdzenia aplikacyjne są opcjonalne, gdy potrzebne jest potwierdzenie przetworzenia.')
]


def fill() -> None:
    register(_T)
