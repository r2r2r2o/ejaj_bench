# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-u-model-danych-aplikacji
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
"""sqlite-u-model-danych-aplikacji — SQLite: narastający stan konta po każdej operacji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-u-model-danych-aplikacji", sql_ordered=True, sql_required_columns={2: "stan"}, domain="sqlite", kind="sql", level=6,
             title="SQLite: narastający stan konta po każdej operacji",
             prompt=(
                 "Tabela `operacje(id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER)` "
                 "to historia wplat i wyplat. Dla kazdej operacji wypisz `konto`, `ts` i stan "
                 "konta po jej zaksiemowaniu (narastajaca suma `kwota` w obrebie konta, liczac od "
                 "najstarszej operacji). Dla kazdego konta posortuj rosnaco po `ts`, a konta "
                 "rosnaco po nazwie. Kolumne ze stanem nazwij `stan`. Zwroc zapytanie SQL."
             ),
             max_tokens=800,
             sql_setup="""
CREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);
INSERT INTO operacje VALUES (1,'A',100,10),(2,'A',-30,20),(3,'B',50,15),(4,'A',20,40),(5,'B',-5,45),(6,'A',-60,50),(7,'B',10,60);
""",
             sql_expected=[("A", 10, 100), ("A", 20, 70), ("A", 40, 90), ("A", 50, 30),
                           ("B", 15, 50), ("B", 45, 45), ("B", 60, 55)],
             # Druga baza: kolejność id różna od ts, nazwy kont różne od kolejności wstawiania,
             # powtórzone kwoty, ułamki, saldo zerowe i konto z jedną operacją.
             sql_fixtures=(("""
CREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);
INSERT INTO operacje VALUES (1,'Omega',2.5,30),(2,'Alfa',-4,50),(3,'Omega',2.5,10),(4,'Alfa',10,20),
                            (5,'Kappa',7,25),(6,'Omega',-5,20),(7,'Alfa',-4,35),(8,'Omega',1.25,40);
""", [("Alfa", 20, 10), ("Alfa", 35, 6), ("Alfa", 50, 2), ("Kappa", 25, 7),
      ("Omega", 10, 2.5), ("Omega", 20, -2.5), ("Omega", 30, 0), ("Omega", 40, 1.25)]),),
             expect="SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS stan FROM operacje ORDER BY konto, ts;",
             solution="SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS stan FROM operacje ORDER BY konto, ts")
]


def fill() -> None:
    register(_T)
