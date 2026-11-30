# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=postgres-h-indeks-nieuzywany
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
"""postgres-h-indeks-nieuzywany — PostgreSQL: indeks jest, a zapytanie i tak skanuje tabelę (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-h-indeks-nieuzywany", domain="postgres", level=4,
             tags=["edge"],
             title="PostgreSQL: indeks jest, a zapytanie i tak skanuje tabelę (H)",
             prompt=(
                 "Kolumna ma indeks B-tree, ale `EXPLAIN ANALYZE` pokazuje Seq Scan. Wyjaśnij "
                 "najczęstsze powody, dla których planner go nie używa — także te, w których "
                 "zapytanie wygląda poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["funkcj", "opakowan", "wyrażen", "wyrazen", "cast", "rzutowan", "nie zachowuje"],
                 ["selektywn", "selectivity", "statystyk", "analyze", "mało wierszy", "malo wierszy"],
                 ["typ", "varchar", "text", "int", "bigint", "niezgodn", "niezgodnos"],
                 ["like", "ilike", "collation", "locale", "wzorca", "wzor"],
                 ["koszt", "opłacal", "oplacal", "seq scan tańsz", "tańsz", "tansz", "planner"],
             ]),
             solution=(
                 "Przy niskiej SELEKTYWNOŚCI lub małej tabeli koszt Seq Scan może być "
                 "niższy niż dostęp przez indeks; nieaktualne STATYSTYKI mogą pogarszać "
                 "szacunki. FUNKCJA na kolumnie, np. lower(kol), może wymagać indeksu "
                 "wyrażeniowego; niezgodny operator, operator class lub TYP też może "
                 "uniemożliwić dopasowanie. Nie każde rzutowanie szkodzi: varchar i text "
                 "są binarnie zgodne i samo kol::text nie wyklucza zwykłego indeksu na varchar. "
                 "LIKE z początkowym wildcardem albo niezgodne COLLATION też mogą mieć "
                 "znaczenie. Sprawdź EXPLAIN ANALYZE, selektywność, statystyki i rzeczywisty "
                 "operator; kwalifikowalność indeksu nie oznacza, że planista uzna go za tańszy."
             ),
             expect="""Funkcja/wyrażenie na kolumnie, niezgodne typy, niska selektywność, nieaktualne statystyki, LIKE z wiodącym wildcardem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: koszt, opłacal, oplacal, seq scan tańsz, tańsz, tansz, planner.""")
]


def fill() -> None:
    register(_T)
