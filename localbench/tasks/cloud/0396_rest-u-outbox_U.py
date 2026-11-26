"""rest-u-outbox — REST: spójność zapisu i publikacji zdarzenia

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-u-outbox", domain="rest", difficulty=5,
             title="REST: spójność zapisu i publikacji zdarzenia",
             prompt=(
                 "Zapis do bazy i publikacja zdarzenia do kolejki muszą być spójne. Opisz wzorzec "
                 "i jego wady."
             ),
             max_tokens=750,
             # F0493: prompt prosi o wzorzec i WADY — alternatywy (saga/2PC)
             # niezamawiane, pełny outbox bez nich dostaje całość.
             evaluator=must_have([
                 ["outbox", "skrzynk"],
                 ["transakcj", "atomow"],
                 ["relay", "publisher", "wysyłk", "polling"],
                 ["at-least-once", "co najmniej raz", "duplikat", "idempotentn"],
                 ["opóźnien", "lag", "latencj"],
             ]),
             solution=(
                 "Wzorzec to OUTBOX: w tej samej TRANSAKCJI co zmiana danych zapisujemy rekord do "
                 "tabeli outbox, a osobny RELAY (publisher, często przez polling albo CDC) czyta "
                 "tabelę i wysyła zdarzenia do kolejki. Zapis staje się ATOMOWY — nie ma sytuacji, "
                 "gdzie dane są w bazie, a zdarzenie zniknęło. Wady: dostarczanie jest "
                 "AT-LEAST-ONCE, więc konsument musi być IDEMPOTENTNY, bo duplikaty się zdarzają; "
                 "pojawia się OPÓŹNIENIE (lag) między commitem a publikacją; rośnie tabela do "
                 "czyszczenia. Alternatywy — SAGA z KOMPENSACJĄ albo DWUFAZOWE zatwierdzanie — są "
                 "znacznie droższe."
             ),
             expect="Outbox w transakcji + relay; at-least-once, lag, idempotencja.")
]


def fill() -> None:
    register(_T)
