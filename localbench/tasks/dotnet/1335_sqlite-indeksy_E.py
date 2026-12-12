# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-indeksy
# verifier_kind=exec
# execution_requirement=always
# capability_group=bazy_orm
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""sqlite-indeksy — SQLite: filtr, sortowanie i LIMIT

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-indeksy", sql_ordered=True, domain="sqlite", kind="sql", level=2,
             title="SQLite: filtr, sortowanie i LIMIT",
             prompt=("Tabela `logi(id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER)` zawiera wpisy "
                     "poziomów `INFO`, `WARN`, `ERROR`. Wypisz `id` trzech wpisów o **największym** "
                     "`czas` (bez względu na poziom), malejąco po `czas`. Zwróć zapytanie SQL."),
             max_tokens=300,
             sql_setup="""
CREATE TABLE logi (id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER);
INSERT INTO logi VALUES (1,'INFO',100), (2,'ERROR',300), (3,'ERROR',200), (4,'WARN',400), (5,'ERROR',500), (6,'INFO',600);
""",
             sql_expected=[(6,), (5,), (4,)],
             sql_fixtures=(("""
CREATE TABLE logi (id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER);
INSERT INTO logi VALUES (11,'ERROR',-20), (17,'INFO',90), (23,'WARN',40),
                        (31,'ERROR',120), (49,'INFO',10);
""", [(31,), (17,), (23,)]),),
             expect="SELECT id FROM logi ORDER BY czas DESC LIMIT 3;",
             solution="SELECT id FROM logi ORDER BY czas DESC LIMIT 3")
]


def fill() -> None:
    register(_T)
