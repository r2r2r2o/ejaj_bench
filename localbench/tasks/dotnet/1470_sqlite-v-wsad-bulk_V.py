# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-v-wsad-bulk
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
"""sqlite-v-wsad-bulk — SQLite: najnowszy wpis w każdym poziomie logu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-v-wsad-bulk", sql_ordered=True, domain="sqlite", kind="sql", level=5,
             title="SQLite: najnowszy wpis w każdym poziomie logu",
             prompt=(
                 "Tabela `logi(id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER)` miesza wpisy "
                 "poziomow `INFO`, `WARN` i `ERROR`. Dla kazdego poziomu wypisz `poziom`, `id` i "
                 "`czas` wpisu o najwiekszym `czas`; przy rownym `czas` wybierz wieksze `id`. "
                 "Posortuj rosnaco po `poziom`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE logi (id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER);
INSERT INTO logi VALUES (1,'INFO',100),(2,'ERROR',300),(3,'ERROR',200),(4,'WARN',400),(5,'ERROR',500),(6,'INFO',450),(7,'WARN',150),(8,'ERROR',500);
""",
             sql_expected=[("ERROR", 8, 500), ("INFO", 6, 450), ("WARN", 4, 400)],
             # Największe id nie ma największego czasu, a maksimum jednego poziomu występuje też w innym.
             sql_fixtures=(("""
CREATE TABLE logi (id INT, poziom TEXT, czas INTEGER);
INSERT INTO logi VALUES (3,'WARN',70),(9,'WARN',70),(12,'WARN',50),(4,'INFO',90),(11,'INFO',70),(2,'ERROR',50),(1,'ERROR',10);
""", [("ERROR", 2, 50), ("INFO", 4, 90), ("WARN", 9, 70)]),),
             expect="SELECT poziom, id, czas FROM logi l WHERE id = (SELECT l2.id FROM logi l2 WHERE l2.poziom = l.poziom ORDER BY l2.czas DESC, l2.id DESC LIMIT 1) ORDER BY poziom;",
             solution="SELECT poziom, id, czas FROM logi l WHERE id = (SELECT l2.id FROM logi l2 WHERE l2.poziom = l.poziom ORDER BY l2.czas DESC, l2.id DESC LIMIT 1) ORDER BY poziom")
]


def fill() -> None:
    register(_T)
