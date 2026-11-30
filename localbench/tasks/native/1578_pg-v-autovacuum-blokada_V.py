# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-v-autovacuum-blokada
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
"""pg-v-autovacuum-blokada — PostgreSQL: autovacuum nie nadąża po masowym usuwaniu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='pg-v-autovacuum-blokada', domain='postgres',
             level=5,
             tags=[],
             title='PostgreSQL: autovacuum nie nadąża po masowym usuwaniu (V)',
             prompt='Po usunięciu większości wierszy tabela zajmuje tyle samo miejsca, zapytania zwalniają, a pliki rosną. Co robi autovacuum i jak to naprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['autovacuum', 'vacuum'],
                 ['martw', 'martwe wiersze', 'dead tuple', 'nieużytk'],
                 ['bloat', 'rozmiar', 'puchnie', 'nie zwraca miejsca', 'nie zwraca miejsca'],
                 ['full', 'przebudow', 'przebuduj', 'pg_repack'],
             ]),
             solution='Usunięcie wierszy w PostgreSQL nie zwalnia miejsca — oznacza je jako MARTWE. Odzyskiwanie przestrzeni i aktualizację statystyk robi AUTOVACUUM, ale przy masowym usuwaniu nie nadąża (albo jest wyłączone dla tabeli), więc pliki rosną i powstaje BLOAT — tabela puchnie, a skany czytają martwe wiersze, stąd spadek wydajności. Naprawa: uruchomić VACUUM (zwalnia miejsce do ponownego użycia w obrębie tabeli), a gdy plik ma się faktycznie zmniejszyć — VACUUM FULL (blokuje tabelę, przepisuje ją od zera) albo narzędzie do przebudowy online (pg_repack). Dodatkowo urealnić progi autovacuum (skala przy dużych tabelach) i sprawdzić, czy nie trzyma blokady długotrwała transakcja, która uniemożliwia sprzątanie.',
             expect="""Usunięcie wierszy w PostgreSQL nie zwalnia miejsca — oznacza je jako MARTWE.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: autovacuum, vacuum, bloat, rozmiar, puchnie, nie zwraca miejsca, nie zwraca miejsca, full, przebudow, przebuduj, pg_repack.""")
]


def fill() -> None:
    register(_T)
