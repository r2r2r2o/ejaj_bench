# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-v-grupowanie-po-null
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""olap-v-grupowanie-po-null — OLAP: agregacja z NULL-ami (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-v-grupowanie-po-null", domain="olap", level=5, tags=["statyczna"],
             title="OLAP: agregacja z NULL-ami (very hard)",
             prompt=(
                 "W kolumnie wymiaru są NULL-e. Po `GROUP BY` raport pokazuje mniej wierszy niż "
                 "oczekiwano, a suma nie zgadza się z detalem. Wyjaśnij oba efekty."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["jeden wiersz", "jedną grupę", "jedna grupe", "grupuje", "trakcie", "null traktowan",
                  "trafiają do jednej"],
                 ["null", "is null"],
                 ["count", "count(*)", "count(1)", "count(kolumn", "liczy"],
                 ["średni", "sredni", "avg", "pomija", "ignoruje"],
                 ["coalesce", "ifnull", "nvl", "isnull", "nullif"],
             ]),
             solution=(
                 "NULL-e po `GROUP BY` trafiają do JEDNEJ grupy (dialekty pokazują ją jako NULL), "
                 "więc wierszy jest mniej niż unikalnych wartości — to nie zgubienie danych. "
                 "Drugi efekt: `COUNT(kolumna)` POMIJA NULL-e (inaczej niż `COUNT(*)`), a `AVG` "
                 "liczy średnią tylko z nie-NULL-i, co zaniża lub zawyża wynik. Poprawka: jawnie "
                 "`COALESCE`/`IFNULL` do etykiety „brak”, albo filtrować `IS NULL` świadomie."
             ),
             expect="NULL-e to jedna grupa; COUNT(kol)/AVG pomijają je — użyj COALESCE.")
]


def fill() -> None:
    register(_T)
