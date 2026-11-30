# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=postgres-h-jsonb-bez-indeksu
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
"""postgres-h-jsonb-bez-indeksu — PostgreSQL: jsonb jest, indeks jest, a zapytanie skanuje (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-h-jsonb-bez-indeksu", domain="postgres",
             level=4, tags=["edge"],
             title="PostgreSQL: jsonb jest, indeks jest, a zapytanie skanuje (H)",
             prompt=(
                 "Tabela ma kolumnę `jsonb` i indeks GIN na całej kolumnie. Zapytanie "
                 "`WHERE dane->>'status' = 'nowe'` i tak robi pełny skan tabeli. Zespół twierdzi, "
                 "że „indeks GIN obsługuje jsonb”. Wyjaśnij, dlaczego nie jest używany, i podaj "
                 "poprawkę."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["wyrażeniow", "wyrazeniow", "expression", "na wyrażeniu", "na wyrazeniu"],
                 # "tekst" USUNIĘTE: trafiało w kon-**tekst**-u (B.2n). Operator `->>`
                # sam zwraca tekst, więc `operator` i `->>` wystarczają.
                ["->>", "operator", "text"],
                 ["jsonb_path_ops", "ścieżk", "sciezk", "ścieżk", "path"],
                 ["dodaj indeks", "utwórz indeks", "utworz indeks", "create index",
                  "indeks na kolumnie", "indeks ie"],
                 ["selektywnoś", "selektywnos", "statystyk", "analyze", "planista", "planner"],
             ]),
             solution=(
                 "Indeks GIN na całej kolumnie jsonb obsługuje operatory ZAWIERANIA (`@>`, `?`, "
                 "`?|`) oraz ścieżki (`@?`), a NIE zwykłe porównanie tekstu wyciągniętego "
                 "operatorem `->>`. `dane->>'status'` zwraca TEKST, a porównanie z literałem "
                 "nie jest operatorem obsługiwanym przez ten indeks — PLANISTA nie ma więc jak "
                 "go użyć i wybiera sekwencyjny skan. Poprawki: (1) dodać indeks WYRAŻENIOWY na "
                 "dokładnie tym wyrażeniu, którego używa zapytanie: `CREATE INDEX ON tabela "
                 "((dane->>'status'))` — wtedy porównanie tekstu trafia w indeks; (2) jeśli "
                 "zapytań o różne klucze jest dużo, użyć indeksu GIN z klasą `jsonb_path_ops` i "
                 "pisać zapytania operatorem zawierania `dane @> '{\"status\": \"nowe\"}'`, bo "
                 "ten operator jest obsługiwany; (3) rozważyć kolumnę generowaną "
                 "(`GENERATED ALWAYS AS (dane->>'status') STORED`) z indeksem — wtedy "
                 "zapytania i indeks są jednoznacznie powiązane. Dodatkowo sprawdzić "
                 "SELEKTYWNOŚĆ i statystyki: indeks nie pomoże, gdy warunek zwraca większość "
                 "wierszy, a po dużej migracji warto uruchomić `ANALYZE`. Zasada: indeks działa "
                 "tylko dla wyrażeń i operatorów, które sam obsługuje — „indeks jest na tej "
                 "kolumnie” nie znaczy „indeks obsługuje każde zapytanie o tę kolumnę”."
             ),
             expect="""GIN obsługuje @> i ścieżki, nie ->> = tekst. Indeks wyrażeniowy lub jsonb_path_ops i @>, plus ANALYZE.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: dodaj indeks, utwórz indeks, utworz indeks, create index, indeks na kolumnie, indeks ie.""")
]


def fill() -> None:
    register(_T)
