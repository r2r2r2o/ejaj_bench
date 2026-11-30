# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-sql-cte
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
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
"""dane-sql-cte — SQL: CTE + okno

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="dane-sql-cte", domain="dane", level=3, lang="pl",
        title="SQL: CTE + okno",
        prompt=(
            "Tabele: `klienci(id, imie, miasto)` i `zamowienia(id, klient_id, kwota, data)`.\n"
            "Napisz zapytanie zwracające `imie`, `data` i `kwota` NAJWIĘKSZEGO zamówienia każdego klienta.\n"
            "Zwróć tylko SQL w bloku ```sql."
        ),
        max_tokens=600, kind="sql",
        sql_setup="""
CREATE TABLE klienci (id INTEGER PRIMARY KEY, imie TEXT, miasto TEXT);
CREATE TABLE zamowienia (id INTEGER PRIMARY KEY, klient_id INTEGER, kwota REAL, data TEXT);
INSERT INTO klienci VALUES (1,'Ala','Warszawa'),(2,'Bob','Kraków'),(3,'Cyd','Gdańsk');
INSERT INTO zamowienia VALUES
 (1,1,100,'2024-01-01'),(2,1,250,'2024-02-01'),(3,2,50,'2024-01-05'),
 (4,1,30,'2024-03-01'),(5,2,70,'2024-04-01'),(6,3,500,'2024-05-01');
""",
        sql_expected=[("Ala", "2024-02-01", 250.0), ("Bob", "2024-04-01", 70.0), ("Cyd", "2024-05-01", 500.0)],
        solution="WITH ranked AS (\n  SELECT z.klient_id, z.data, z.kwota,\n         ROW_NUMBER() OVER (PARTITION BY z.klient_id ORDER BY z.kwota DESC) AS rn\n  FROM zamowienia z\n)\nSELECT k.imie, r.data, r.kwota FROM ranked r JOIN klienci k ON k.id = r.klient_id WHERE r.rn = 1;",
        expect="""WITH ranked AS (
  SELECT z.klient_id, z.data, z.kwota,
         ROW_NUMBER() OVER (PARTITION BY z.klient_id ORDER BY z.kwota DESC) AS rn
  FROM zamowienia z
)
SELECT k.imie, r.data, r.kwota FROM ranked r JOIN klienci k ON k.id = r.klient_id WHERE r.rn = 1;""",
    )
]


def fill() -> None:
    register(_T)
