# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-v-jeden-pisarz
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""sqlite-v-jeden-pisarz — SQLite: zapis blokuje wszystkich (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='sqlite-v-jeden-pisarz', domain='sqlite',
             level=5,
             tags=[],
             title='SQLite: zapis blokuje wszystkich (V)',
             prompt='Aplikacja z wieloma wątkami dostaje błędy „baza zajęta”, choć czyta równolegle. Jak działa blokowanie w SQLite i co poprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['jeden pisarz', 'jednego pisarza', 'tylko jednego'],
                 ['wal', 'write-ahead'],
                 ['bazy zajętej', 'busy timeout', 'limit oczekiwania'],
                 ['kolejce', 'serializowan', 'jednym wątku', 'jednym watku'],
             ]),
             solution='SQLite dopuszcza wielu CZYTELNIKÓW, ale tylko JEDNEGO pisarza w danej chwili — zapis jest SERIALIZOWANY i blokuje bazę. Przy domyślnym trybie dziennikowym długi zapis blokuje też czytających, stąd błędy „baza zajęta”. Poprawki: włączyć tryb WAL, który pozwala czytać podczas zapisu, ustawić limit oczekiwania (busy timeout) zamiast natychmiastowego błędu oraz zbierać zapisy w JEDNYM wątku albo KOLEJCE, żeby nie konkurowały. Wydajność podnosi też grupowanie wielu zapisów w jednej transakcji. Zasada: SQLite jest świetny dla jednego pisarza i wielu czytelników; przy dużym współbieżnym zapisie potrzebny jest serwer bazodanowy.',
             expect="""SQLite dopuszcza wielu CZYTELNIKÓW, ale tylko JEDNEGO pisarza w danej chwili — zapis jest SERIALIZOWANY i blokuje bazę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wal, write-ahead, bazy zajętej, busy timeout, limit oczekiwania.""")
]


def fill() -> None:
    register(_T)
