# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-h-typ-kolumny
# verifier_kind=exec
# execution_requirement=always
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""sqlite-h-typ-kolumny — SQLite: wybrać tylko wiersze z poprawnym typem wartości

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-h-typ-kolumny", sql_ordered=True, domain="sqlite", kind="sql", level=4,
             tags=["edge"],
             title="SQLite: wybrać tylko wiersze z poprawnym typem wartości",
             prompt=(
                 "Kolumna `wartosc` w tabeli `pomiary` ma mieszane typy: czesc wierszy to liczby "
                 "(przechowywane jako integer albo real), czesc to tekst, jest tez wartosc pusta. "
                 "Wypisz `id` i `wartosc` wierszy, w ktorych `wartosc` jest przechowywana jako "
                 "liczba (integer albo real), posortowane rosnaco po `wartosc`, a przy rownych "
                 "wartosciach rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=600,
             sql_setup="""
CREATE TABLE pomiary (id INTEGER PRIMARY KEY, wartosc NUMERIC);
INSERT INTO pomiary VALUES (1,'10'),(2,10),(3,'12.5'),(4,'brak'),(5,NULL),(6,'3'),(7,'1e3'),(8,0),(9,-7);
""",
             sql_expected=[(9, -7), (8, 0), (6, 3.0), (1, 10.0), (2, 10.0), (3, 12.5), (7, 1000.0)],
             # Kolumna bez typu: napis '10' zostaje napisem, a liczby bywają ułamkowe i równe.
             sql_fixtures=(("""
CREATE TABLE pomiary (id INT, wartosc);
INSERT INTO pomiary VALUES (9,2.5),(4,2.5),(1,'10'),(2,NULL),(3,7),(5,'2.5'),(6,-1.25),(7,x'31');
""", [(6, -1.25), (4, 2.5), (9, 2.5), (3, 7)]),),
             expect="SELECT id, wartosc FROM pomiary WHERE typeof(wartosc) IN ('integer','real') ORDER BY wartosc, id;",
             solution="SELECT id, wartosc FROM pomiary WHERE typeof(wartosc) IN ('integer','real') ORDER BY wartosc, id")
]


def fill() -> None:
    register(_T)
