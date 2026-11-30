# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=postgres-u-kolejnosc-kolumn-w-indeksie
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
"""postgres-u-kolejnosc-kolumn-w-indeksie — PostgreSQL: indeks jest, a zajętość tabeli rośnie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="postgres-u-kolejnosc-kolumn-w-indeksie", domain="postgres",
             level=6,
             title="PostgreSQL: indeks jest, a zajętość tabeli rośnie (U)",
             prompt=(
                 "Tabela ma indeks złożony na (status, data_utworzenia). Zapytanie filtruje po "
                 "samej `data_utworzenia` z zakresem i nie używa indeksu; pełny skan trwa coraz "
                 "dłużej, bo tabela rośnie. Zespół chce dodać drugi, identyczny indeks, tylko z "
                 "odwróconą kolejnością kolumn. Oceń ten pomysł i podaj lepsze rozwiązanie."
             ),
             max_tokens=1050,
             evaluator=reject_specific_claim(must_have([
                 ["pierwsz", "lewa", "lewy", "prefiks"],
                 ["może filtrować", "moze filtrowac", "może korzystać", "moze korzystac", "możliw", "mozliw", "pełn", "peln", "skip scan"],
                 ["drzew", "b-tree", "btree", "posortowan"],
                 ["dwa indeks", "dwóch indeks", "drog", "koszt zapisu", "koszty zapisu", "kosztem zapisu"],
                 ["częściow", "czesciow", "jeden indeks", "przeprojekt", "kolejnoś", "explain"],
             ]), [r"nie moze skorzystac z indeksu", r"indeks dziala tylko po lewym prefiksie"]),
             solution=(
                 "B-tree jest uporządkowane najpierw po pierwszej kolumnie. Lewy prefiks "
                 "wpływa na wydajność, nie na samą możliwość użycia: indeks (status, data_utworzenia) "
                 "może filtrować po samej dacie, ale może wymagać pełnego skanu indeksu, "
                 "a planista może wybrać skan tabeli. W PostgreSQL 18 możliwy jest skip scan, "
                 "jeśli jest opłacalny. Drugi indeks zwiększa koszty zapisu i zajmuje miejsce; "
                 "warto rozważyć jeden indeks na dacie lub zmianę kolejności kolumn zależnie "
                 "od pozostałych zapytań. Sprawdź selektywność, statystyki i EXPLAIN."
             ),
             expect="""Lewy prefiks wpływa na efektywność B-tree, nie na samą możliwość użycia; dobór indeksu sprawdzić przez EXPLAIN.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: dwa indeks, dwóch indeks, drog, koszt zapisu, koszty zapisu, kosztem zapisu.""")
]


def fill() -> None:
    register(_T)
