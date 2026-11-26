"""bledy-h-retry-bez-backoff — Błędy: ponawianie bez odstępu (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bledy-h-retry-bez-backoff', domain='bledy', difficulty=3, tags=["edge"],
             title='Błędy: ponawianie bez odstępu (H)',
             prompt='Usługa odpowiada błędem 503 i ma tysiąc klientów ponawiających natychmiast. Co się stanie i jak zbudować poprawne ponawianie?',
             max_tokens=900,
             evaluator=must_have([
                 ['burza', 'storm', 'zalew', 'lawin', 'retry storm'],
                 ['backoff', 'ods', 'opóźnien', 'opoznien', 'wykładnicz', 'wykladnicz'],
                 ['jitter', 'losow'],
                 ['limit', 'budżet', 'circuit', 'przestan', 'przestań'],
             ]),
             solution='Natychmiastowe ponawianie przez wszystkich klientów tworzy BURZĘ PONOWIEŃ (retry storm): usługa po błędzie dostaje natychmiast drugie tyle żądań, więc nigdy nie wychodzi z przeciążenia — awaria się utrwala, zamiast się skończyć. Poprawne ponawianie ma cztery elementy: (1) BACKOFF — odstęp rosnący WYKŁADNICZO (1 s, 2 s, 4 s…); (2) JITTER — losowa składowa, żeby klienci nie ponawiali w tej samej chwili (bez tego wszyscy wracają synchronicznie); (3) LIMIT prób i całkowitego czasu — po którym błąd jest zgłaszany, a nie ponawiany w nieskończoność; (4) ponawiaj TYLKO błędy przejściowe (503, timeout) i tylko operacje IDEMPOTENTNE. Do tego CIRCUIT BREAKER po stronie klienta: gdy błędy są masowe, przestań wołać na chwilę, żeby dać usłudze wstać.',
             expect='Burza ponowień dusi usługę. Poprawnie: wykładniczy backoff + jitter + limit prób i czasu + ponawianie tylko błędów przejściowych i idempotentnych; circuit breaker.')
]


def fill() -> None:
    register(_T)
