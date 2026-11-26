"""bledy-u-timeout-a-states — Błędy: limit czasu zabija poprawną operację (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bledy-u-timeout-a-states', domain='bledy',
             difficulty=5,
             tags=[],
             title='Błędy: limit czasu zabija poprawną operację (U)',
             prompt='Operacja przekracza limit czasu u klienta, ale kończy się po stronie serwera poprawnie. Klient raportuje błąd, a stan zdążył się zmienić. Jak to obsłużyć?',
             max_tokens=1100,
             evaluator=must_have([
                 ['timeout', 'limit czasu', 'przekroczeni'],
                 ['nie znaczy', 'nie wiadomo', 'stan nieostateczn', 'nieostateczn'],
                 ['odpyt', 'sprawdz', 'status', 'wynik', 'potwierdzen'],
                 ['kompensacj', 'wycof', 'idempotent', 'ponow'],
             ]),
             solution='Timeout to brak odpowiedzi, a nie brak wykonania: serwer mógł zakończyć operację POPRAWNIE, a klient tego nie wie. Dlatego nie wolno traktować błędu limitu czasu jako porażki i cofać po omacku. Poprawnie: po timeoucie ODPYTAĆ o STATUS operacji (jeśli system prowadzi identyfikator operacji), a przy braku takiej możliwości — ponowić operację ZABEZPIECZONĄ kluczem idempotencji albo wykonać KOMPENSACJĘ opartą na sprawdzonym stanie. Wniosek: stan po timeoucie jest NIEOSTATECZNY i trzeba go ustalić, zanim podejmie się decyzję. Zasada: brak odpowiedzi to brak wiedzy, nie dowód niepowodzenia.')
]


def fill() -> None:
    register(_T)
