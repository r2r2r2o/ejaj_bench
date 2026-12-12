# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-v-plan-zapytania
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
"""sqlite-v-plan-zapytania — SQLite: znaleźć konta niezgodne z zapisem operacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-v-plan-zapytania", sql_ordered=True, domain="sqlite", kind="sql", level=5,
             title="SQLite: znaleźć konta niezgodne z zapisem operacji",
             prompt=(
                 "Tabela `konta(id, saldo)` powinna zgadzac sie z suma `kwota` z tabeli "
                 "`operacje(id_konta, kwota)`. Wypisz `id` kont, dla ktorych zapisane `saldo` "
                 "roznis sie od sumy operacji (konto bez operacji ma sume zero). Posortuj rosnaco "
                 "po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE konta (id INTEGER PRIMARY KEY, saldo NUMERIC);
CREATE TABLE operacje (id INTEGER PRIMARY KEY, id_konta INTEGER, kwota NUMERIC);
INSERT INTO konta VALUES (1,150),(2,0),(3,40),(4,-5);
INSERT INTO operacje VALUES (1,1,100),(2,1,50),(3,2,-10),(4,2,10),(5,3,50);
""",
             sql_expected=[(3,), (4,)],
             sql_fixtures=(("""
CREATE TABLE konta (id INTEGER PRIMARY KEY, saldo NUMERIC);
CREATE TABLE operacje (id INTEGER PRIMARY KEY, id_konta INTEGER, kwota NUMERIC);
INSERT INTO konta VALUES (12,7.5),(19,0),(26,60),(31,-6),(45,0),(57,-3);
INSERT INTO operacje VALUES (1,12,2.25),(2,12,2.25),(3,26,30),(4,26,30),
                            (5,31,-10),(6,31,2),(7,45,11),(8,45,-11);
""", [(12,), (31,), (57,)]),),
             expect="SELECT k.id FROM konta k LEFT JOIN operacje o ON o.id_konta = k.id GROUP BY k.id, k.saldo HAVING k.saldo <> COALESCE(SUM(o.kwota), 0) ORDER BY k.id;",
             solution="SELECT k.id FROM konta k LEFT JOIN operacje o ON o.id_konta = k.id GROUP BY k.id, k.saldo HAVING k.saldo <> COALESCE(SUM(o.kwota), 0) ORDER BY k.id")
]


def fill() -> None:
    register(_T)
