# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-u-blokada-a-transakcja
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
"""pg-u-blokada-a-transakcja — PostgreSQL: zapytanie czeka i blokuje innych (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='pg-u-blokada-a-transakcja', domain='postgres',
             level=6,
             tags=[],
             title='PostgreSQL: zapytanie czeka i blokuje innych (U)',
             prompt='Jedno zapytanie wisi, a kolejne operacje na tej samej tabeli czekają. Jak ustalić, kto blokuje i co zrobić, żeby nie zabić złej sesji?',
             max_tokens=1100,
             evaluator=must_have([
                 ['pg_locks', 'blokady', 'łańcuch blokad', 'lancuch blokad'],
                 ['oczekującą', 'oczekujaca', 'wisi', 'identyfikator procesu'],
                 ['idle in transaction', 'porzucona', 'bezczynności', 'bezczynnosci'],
                 ['anulować zapytanie', 'anulowac zapytanie', 'pierwszą z brzegu'],
             ]),
             solution='Trzeba ustalić łańcuch BLOKAD: zapytać o BLOKADY i sesje oczekujące, a potem powiązać oczekującą SESJĘ z tą, która trzyma blokadę — w praktyce przez identyfikator PROCESU i widoki systemowe. Częsta przyczyna to TRANSKAKCJA otwarta i porzucona (stan bezczynności w transakcji), która trzyma blokadę bez końca. Po ustaleniu: zakończyć właściwą sesję (anulować zapytanie albo ROLLBACK), a nie pierwszą z brzegu — zabicie złej może przerwać poprawną operację. Dodatkowo ustawić limity czasu dla bezczynnych transakcji. Zasada: najpierw zdiagnozować łańcuch, potem przerywać; „restart bazy” to ostateczność.', expect="""Trzeba ustalić łańcuch BLOKAD: zapytać o BLOKADY i sesje oczekujące, a potem powiązać oczekującą SESJĘ z tą, która trzyma blokadę — w praktyce przez identyfikator PROCESU i widoki systemowe. Częsta przyczyna to TRANSKAKCJA otwarta i porzucona (stan bezczynności w transakcji), która trzyma blokadę bez końca. Po ustaleniu: zakończyć właściwą sesję (anulować zapytanie albo ROLLBACK), a nie pierwszą z brzegu — zabicie złej może przerwać poprawną operację. Dodatkowo ustawić limity czasu dla bezczynnych transakcji. Zasada: najpierw zdiagnozować łańcuch, potem przerywać; „restart bazy” to ostateczność.""")
]


def fill() -> None:
    register(_T)
