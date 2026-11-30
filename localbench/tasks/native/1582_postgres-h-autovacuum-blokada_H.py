# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=postgres-h-autovacuum-blokada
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
"""postgres-h-autovacuum-blokada — PostgreSQL: autovacuum a blokady (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='postgres-h-autovacuum-blokada', domain='postgres', level=4, tags=["edge"],
             title='PostgreSQL: autovacuum a blokady (H)',
             prompt='Migracja ALTER TABLE na dużej tabeli czeka godzinami na blokadę. Co ją trzyma i jak uniknąć czekania?',
             max_tokens=900,
             evaluator=reject_specific_claim(must_have([
                 ['transakcj', 'vacuum', 'blokuj'],
                 ['access exclusive', 'wyklucza wszystko', 'kolejce'],
                 ['lock_timeout', 'lock timeout', 'statement_timeout'],
                 ['pg_stat_activity', 'pg_locks', 'pg_blocking_pids', 'która sesja', 'ktora sesja'],
             ]), [r'autovacuum[^.]{0,100}trzyma blokade, dopoki nie skonczy']),
             solution='ALTER TABLE wymagające ACCESS EXCLUSIVE czeka na konfliktującą blokadę. Sprawdź pg_blocking_pids(), pg_stat_activity i pg_locks: przyczyną może być długa transakcja lub ręczny VACUUM. Zwykły autovacuum jest zwykle przerywany przy żądaniu konfliktującej blokady; pracownik zapobiegający wraparound stanowi wyjątek i nie jest przerywany w ten sposób. Ustaw lock_timeout i ponawiaj migrację poza szczytem, by ograniczyć kolejkę. Nie zakładaj jednej przyczyny bez diagnostyki.',
             expect="""Zidentyfikuj faktyczną blokadę; zwykły autovacuum może zostać przerwany, anti-wraparound nie; lock_timeout i diagnostyka.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: access exclusive, wyklucza wszystko, kolejce, pg_stat_activity, pg_locks, pg_blocking_pids, która sesja, ktora sesja.""")
]


def fill() -> None:
    register(_T)
