"""bledy-v-retry-bez-idempotencji — Błędy: ponawianie operacji niezidempotentnej (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bledy-v-retry-bez-idempotencji', domain='bledy',
             difficulty=4,
             tags=[],
             title='Błędy: ponawianie operacji niezidempotentnej (V)',
             prompt='Po timeoucie system ponawia operację i powstają dwa zamówienia. Operacja nie jest idempotentna. Jak bezpiecznie ponawiać?',
             max_tokens=950,
             evaluator=must_have([
                 ['idempotent', 'idempotencj'],
                 ['klucz', 'identyfikator', 'token'],
                 ['duplikat', 'dwa razy', 'powtór', 'powtorz'],
                 ['zapisz', 'rejestr', 'stan', 'sprawdz'],
             ]),
             solution='Ponawianie jest bezpieczne tylko dla operacji IDEMPOTENTNYCH — takich, których wielokrotne wykonanie daje ten sam skutek. Zamówienie tworzone bez zabezpieczenia taką operacją nie jest, stąd DUPLIKAT po timeoucie. Rozwiązanie: nadać żądaniu KLUCZ idempotencji generowany przez klienta i przechowywać go razem z wynikiem; powtórne żądanie z tym samym kluczem zwraca ZAPISANY wynik zamiast wykonywać operację ponownie. Drugi wariant: przed ponowieniem SPRAWDZIĆ STAN (czy rekord już istnieje) — ale to działa tylko wtedy, gdy stan da się jednoznacznie rozpoznać po danych żądania. Zasada: timeout nie znaczy „nie wykonano”, więc każde ponowienie musi być zabezpieczone kluczem albo sprawdzeniem stanu.',
             expect='Ponawianie jest bezpieczne tylko dla operacji IDEMPOTENTNYCH — takich, których wielokrotne wykonanie daje ten sam skutek.')
]


def fill() -> None:
    register(_T)
