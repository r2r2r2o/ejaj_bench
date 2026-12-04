# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-podstawy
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
"""sqlite-podstawy — SQLite: SELECT i typy dynamiczne (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-podstawy", sql_ordered=True, domain="sqlite", kind="sql", level=1,
             title="SQLite: SELECT i typy dynamiczne (banalne)",
             prompt=("W tabeli `pracownicy(id INTEGER, imie TEXT, pensja REAL)` wypisz `imie` i "
                     "`pensja` (kolumny w tej kolejności) pracowników z pensją powyżej 4000, "
                     "posortowanych malejąco po pensji. "
                     "Zwróć zapytanie SQL."),
             max_tokens=300,
             sql_setup="""
CREATE TABLE pracownicy (id INTEGER PRIMARY KEY, imie TEXT, pensja REAL);
INSERT INTO pracownicy VALUES (1,'Ala',5000), (2,'Bob',3500), (3,'Cyril',4200),
    (4,'Granica',4000), (5,'Daria',6100), (6,'Ewa',4000.25), (7,'Filip',3999.75);
""",
             sql_expected=[("Daria", 6100.0), ("Ala", 5000.0), ("Cyril", 4200.0), ("Ewa", 4000.25)],
             expect="SELECT imie, pensja FROM pracownicy WHERE pensja > 4000 ORDER BY pensja DESC;",
             solution="SELECT imie, pensja FROM pracownicy WHERE pensja > 4000 ORDER BY pensja DESC")
]


def fill() -> None:
    register(_T)
