# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-u-wybor-silnika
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
"""sqlite-u-wybor-silnika — SQLite: stan konta na wskazany moment

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-u-wybor-silnika", sql_ordered=True, sql_required_columns={1: "stan"}, domain="sqlite", kind="sql", level=6,
             title="SQLite: stan konta na wskazany moment",
             prompt=(
                 "Tabela `operacje(id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER)` "
                 "zawiera historie wplat (kwoty dodatnie) i wyplat (ujemne). Wypisz `konto` i "
                 "stan konta (sume `kwota`) na moment `ts <= 40`, tylko dla operacji "
                 "uwzglednionych w tym zakresie, posortowane rosnaco po `konto`. Kolumne ze stanem "
                 "nazwij `stan`. Zwroc zapytanie SQL."
             ),
             max_tokens=800,
             sql_setup="""
CREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);
INSERT INTO operacje VALUES (1,'A',100,10),(2,'A',-30,20),(3,'B',50,15),(4,'A',20,40),(5,'B',-5,45),(6,'A',-60,50),(7,'B',10,60);
""",
             sql_expected=[("A", 90), ("B", 50)],
             sql_fixtures=(("""
CREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);
INSERT INTO operacje VALUES (1,'Zeta',4.5,40),(2,'Delta',-7.5,15),(3,'Delta',-7.5,15),
                            (4,'Zeta',-2,41),(5,'Gamma',99,41),(6,'Beta',2,5),
                            (7,'Beta',-2,40),(8,'Zeta',-1,39);
""", [("Beta", 0), ("Delta", -15), ("Zeta", 3.5)]),),
             expect="SELECT konto, SUM(kwota) AS stan FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto;",
             solution="SELECT konto, SUM(kwota) AS stan FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto")
]


def fill() -> None:
    register(_T)
