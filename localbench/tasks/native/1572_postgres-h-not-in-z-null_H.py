# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=postgres-h-not-in-z-null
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
"""postgres-h-not-in-z-null — PostgreSQL: NOT IN z NULL zwraca zero wierszy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-h-not-in-z-null", domain="postgres",
             level=4, tags=["edge"],
             title="PostgreSQL: NOT IN z NULL zwraca zero wierszy (H)",
             prompt=(
                 "Zapytanie `SELECT * FROM klienci WHERE id NOT IN (SELECT klient_id FROM zamowienia) "
                 "ma zwrócić klientów bez zamówień. Zwraca ZERO wierszy, choć tacy klienci "
                 "istnieją. W tabeli `zamowienia` kolumna `klient_id` dopuszcza NULL i jest "
                 "jeden taki wiersz. Wyjaśnij mechanizm i podaj dwie poprawki."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["trójwartościow", "trojwartosciow", "trzywartościow", "trzywartosciow", "unknown",
                  "nieznan"],
                 ["null"],
                 ["not in", "not in"],
                 ["not exists", "left join", "is not null", "antijoin", "anti-join"],
                 ["pusty", "none", "nie wiadomo", "nigdy nie jest prawdzi"],
             ]),
             solution=(
                 "To skutek logiki TRÓJWARTOŚCIOWEJ. Wyrażenie `id NOT IN (a, b, NULL)` rozwija się "
                 "do `id <> a AND id <> b AND id <> NULL`. Każde porównanie z NULL daje UNKNOWN, "
                 "a `TRUE AND UNKNOWN` to UNKNOWN — ani prawda, ani fałsz. W klauzuli WHERE "
                 "wiersz zostaje tylko wtedy, gdy warunek jest prawdziwy, więc UNKNOWN odrzuca "
                 "wszystkie wiersze: filtr staje się PUSTY i nie wiadomo dlaczego, bo predykat "
                 "wygląda niewinnie. Wystarczy JEDEN NULL w podzapytaniu, żeby `NOT IN` przestał "
                 "cokolwiek zwracać — przy dowolnej liczbie poprawnych wierszy. Poprawki: "
                 "(1) `NOT EXISTS (SELECT 1 FROM zamowienia z WHERE z.klient_id = k.id)` — "
                 "istnienie sprawdzane jest osobnym predykatem i NULL w porównaniu po prostu nie "
                 "znajduje dopasowania, co jest semantyką, której oczekujemy; (2) `LEFT JOIN ... "
                 "WHERE z.klient_id IS NULL` (antijoin), albo (3) dopisanie `WHERE klient_id IS "
                 "NOT NULL` w podzapytaniu, jeśli NULL-e nie mają znaczenia. Najczęstsza wersja "
                 "błędu to `NOT IN` z listą parametrów zawierającą NULL — np. z aplikacji, która "
                 "przekazała niezainicjalizowaną zmienną. `IN` (bez NOT) jest bezpieczniejszy: "
                 "NULL tylko nie dopasowuje, nie wywraca całego predykatu."
             ),
             expect="""NULL daje UNKNOWN, a TRUE AND UNKNOWN = UNKNOWN → filtr pusty. Użyć NOT EXISTS lub LEFT JOIN … IS NULL.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: not in, not in.""")
]


def fill() -> None:
    register(_T)
