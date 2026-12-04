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

_REFERENCE = """WITH ranked AS (
  SELECT z.klient_id, z.data, z.kwota,
         ROW_NUMBER() OVER (PARTITION BY z.klient_id ORDER BY z.kwota DESC, z.id DESC) AS rn
  FROM zamowienia z
)
SELECT k.imie, r.data, r.kwota FROM ranked r JOIN klienci k ON k.id = r.klient_id WHERE r.rn = 1;"""

_T: list[Task] = [
    Task(
        key="dane-sql-cte", domain="dane", level=3, lang="pl",
        title="SQL: CTE + okno",
        prompt=(
            "Tabele: `klienci(id, imie, miasto)` i `zamowienia(id, klient_id, kwota, data)`.\n"
            "Dla każdego klienta z zamówieniami zwróć `imie`, `data` i `kwota` jednego zamówienia "
            "o największej kwocie. Przy remisie wybierz zamówienie o największym `zamowienia.id`. "
            "Pomiń klientów bez zamówień. Kwoty nie są NULL, a kolejność wierszy jest dowolna.\n"
            "Zwróć tylko SQL w bloku ```sql."
        ),
        max_tokens=600, kind="sql",
        sql_require_single_block=True,
        sql_setup="""
CREATE TABLE klienci (id INTEGER PRIMARY KEY, imie TEXT, miasto TEXT);
CREATE TABLE zamowienia (id INTEGER PRIMARY KEY, klient_id INTEGER, kwota REAL NOT NULL, data TEXT);
INSERT INTO klienci VALUES
 (1,'Ala','Warszawa'),(2,'Bob','Kraków'),(3,'Cyd','Gdańsk'),(4,'Dan','Warszawa'),(5,'Ala','Warszawa');
-- ID rozstrzyga remis, ale nie zawsze wskazuje wcześniejszą ani późniejszą datę.
INSERT INTO zamowienia VALUES
 (1,1,100,'2024-01-01'),(2,1,250,'2024-02-01'),(3,2,50,'2024-01-05'),
 (4,1,30,'2024-03-01'),(5,2,70,'2024-04-01'),(6,3,500,'2024-05-01'),
 (7,1,250,'2024-06-01'),(8,2,70,'2024-01-03'),(9,2,40,'2024-07-01'),
 (10,5,15,'2024-07-02'),(11,1,20,'2024-07-03');
""",
        sql_expected=[("Ala", "2024-06-01", 250.0), ("Bob", "2024-01-03", 70.0),
                      ("Cyd", "2024-05-01", 500.0), ("Ala", "2024-07-02", 15.0)],
        solution=_REFERENCE,
        expect=_REFERENCE,
    )
]


def fill() -> None:
    register(_T)
