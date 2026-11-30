# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-h-wal-a-wiele-procesow
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""sqlite-h-wal-a-wiele-procesow — SQLite: WAL a wielu piszących (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='sqlite-h-wal-a-wiele-procesow', domain='sqlite', level=4, tags=["edge"],
             title='SQLite: WAL a wielu piszących (H)',
             prompt='Po włączeniu WAL baza nadal zgłasza „database is locked” przy dwóch procesach piszących. Co jest prawdą o WAL i jak to rozwiązać?',
             max_tokens=900,
             evaluator=must_have([
                 ['jeden pisarz', 'jeden piszący', 'jednego pisarza', 'serializuje', 'serializuj'],
                 ['czytelnicy', 'czytac', 'czytać', 'czytelnik'],
                 ['busy_timeout', 'busy timeout', 'timeout'],
                 ['kolejk', 'kolejkuj', 'jeden pisarz w aplikacji', 'sprobuj ponownie', 'spróbuj ponownie'],
             ]),
             solution='WAL zmienia tylko tyle, że CZYTELNICY nie blokują się wzajemnie ani nie blokują pisarza — ale PISARZY może być nadal tylko JEDEN naraz. SQLite serializuje zapisy globalnie (zamek na poziomie bazy), więc dwa procesy piszące zawsze będą się wykluczać; WAL sprawia, że zamiast natychmiastowego błędu można chwilę poczekać. Rozwiązania: ustaw busy_timeout (np. 5000 ms), żeby zamiast od razu błędu baza czekała na zwolnienie zamka; KOLEJKUJ zapisy w jednym procesie (wzorzec jednego pisarza, reszta wysyła zadania przez kolejkę); używaj krótkich transakcji (nie trzymaj otwartej transakcji podczas I/O). Dodatkowa pułapka: WAL nie działa na wszystkich systemach plików (np. sieciowych) i wymaga, by procesy miały dostęp do katalogu z plikami -wal i -shm. Przy dużej współbieżności zapisu SQLite po prostu nie jest właściwym wyborem.',
             expect="""WAL nie pozwala na wielu PISARZY — zapisy są nadal serializowane; daje czytelnikom równoległość. Rozwiązanie: busy_timeout, kolejka zapisów w jednym procesie, krótkie transakcje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jeden pisarz, jeden piszący, jednego pisarza, serializuje, serializuj.""")
]


def fill() -> None:
    register(_T)
