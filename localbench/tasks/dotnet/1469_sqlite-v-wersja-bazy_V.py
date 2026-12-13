# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-v-wersja-bazy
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
"""sqlite-v-wersja-bazy — SQLite: wykryć duplikaty w zaimportowanych danych

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-v-wersja-bazy", sql_ordered=True, domain="sqlite", kind="sql", level=5,
             title="SQLite: wykryć duplikaty w zaimportowanych danych",
             prompt=(
                 "Po imporcie w tabeli `import_wiersze(id, email, ts)` sa powtorzone adresy. "
                 "Wypisz `email` wystepujace wiecej niz raz oraz liczbe jego wystapien, "
                 "posortowane malejaco po liczbie wystapien, a przy rownych liczbach rosnaco po "
                 "`email`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE import_wiersze (id INTEGER PRIMARY KEY, email TEXT, ts INTEGER);
INSERT INTO import_wiersze VALUES (1,'a@x.pl',10),(2,'b@x.pl',10),(3,'a@x.pl',20),(4,'c@x.pl',30),(5,'b@x.pl',20),(6,'a@x.pl',30);
""",
             sql_expected=[("a@x.pl", 3), ("b@x.pl", 2)],
             # Druga baza: kolejność liczności odwrotna do alfabetu, remis liczności rozstrzygany
             # przez `email`, powtórzone pary (email, ts) i adresy z jednym wystąpieniem.
             sql_fixtures=(("""
CREATE TABLE import_wiersze (id INTEGER PRIMARY KEY, email TEXT, ts INTEGER);
INSERT INTO import_wiersze VALUES (1,'zed@x.pl',5),(2,'bob@x.pl',5),(3,'cat@x.pl',7),(4,'amy@x.pl',8),(5,'zed@x.pl',5),
                                  (6,'dan@x.pl',9),(7,'cat@x.pl',9),(8,'bob@x.pl',10),(9,'zed@x.pl',11),(10,'amy@x.pl',12),
                                  (11,'eve@x.pl',12),(12,'cat@x.pl',13),(13,'zed@x.pl',14);
""", [("zed@x.pl", 4), ("cat@x.pl", 3), ("amy@x.pl", 2), ("bob@x.pl", 2)]),),
             expect="SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY COUNT(*) DESC, email;",
             solution="SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY COUNT(*) DESC, email")
]


def fill() -> None:
    register(_T)
