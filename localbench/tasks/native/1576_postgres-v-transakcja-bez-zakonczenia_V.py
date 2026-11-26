"""postgres-v-transakcja-bez-zakonczenia — PostgreSQL: sesja trzyma blokadę od godziny (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-v-transakcja-bez-zakonczenia", domain="postgres",
             difficulty=4,
             title="PostgreSQL: sesja trzyma blokadę od godziny (V)",
             prompt=(
                 "Aplikacja otwiera transakcję, wykonuje kilka zapytań i — w jednej ze ścieżek "
                 "błędnych — kończy obsługę żądania bez potwierdzenia ani wycofania. Po pewnym "
                 "czasie inne zapytania zaczynają czekać, a baza rośnie. Co się dzieje i jak "
                 "temu zapobiec?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["transakcja otwart", "otwarta transakcj", "nie zostaje zamknięt", "wisi",
                  "idle in transaction", "bezczynn"],
                 ["blokad", "lock", "zamk", "zamek"],
                 ["autocommit", "context manager", "with", "try/finally", "połączeni", "połączen",
                  "puli"],
                 ["idle_in_transaction_session_timeout", "timeout", "statement_timeout",
                  "limit czasu"],
                 ["vacuum", "martwe wiersze", "martwych wierszy", "puchnie", "nadmuchan",
                  "nie usunie", "nie może usun"],
             ]),
             solution=(
                 "Połączenie wraca do PULI z OTWARTĄ TRANSAKCJĄ w stanie BEZCZYNNYM (idle in "
                 "transaction). Transakcja nie została zamknięta, więc trzyma BLOKADY na "
                 "wierszach i widzi stary snapshot — inne zapytania, które chcą zmienić te same "
                 "wiersze, czekają, a jeśli czekają długo, to same zaczynają się kumulować. "
                 "Dodatkowo otwarta transakcja blokuje usuwanie MARTWYCH WIERSZY przez VACUUM, "
                 "więc tabela PUCHNIE i rośnie zajęte miejsce — dokładnie to widać w objawach. "
                 "Przyczyną jest brak jawnego zakończenia w ścieżce błędnej. Poprawki: (1) "
                 "zawsze kończyć transakcję — najlepiej przez blok `with` / CONTEXT MANAGER albo "
                 "`try/finally`, które robią `rollback` przy wyjątku; (2) ustawić na poziomie "
                 "sesji lub serwera `idle_in_transaction_session_timeout` (oraz "
                 "`statement_timeout`), żeby baza sama zrywała zawieszone sesje; (3) sprawdzić "
                 "warstwę połączeń: pula powinna czyścić stan sesji przy zwrocie (reset "
                 "connection), a aplikacja nie powinna trzymać połączenia podczas oczekiwania "
                 "na zewnętrzne wywołania. Diagnostyka: widok `pg_stat_activity`, kolumna "
                 "`state` = `idle in transaction` i czas `state_change`."
             ),
             expect="Idle in transaction: niezamknięta transakcja trzyma blokady i blokuje VACUUM. "
                    "Try/finally, context manager i idle_in_transaction_session_timeout.")
]


def fill() -> None:
    register(_T)
