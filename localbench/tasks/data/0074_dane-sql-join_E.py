# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-sql-join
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
"""dane-sql-join — SQL: JOIN i agregacja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="dane-sql-join", sql_ordered=True, domain="dane", level=2, lang="pl",
        title="SQL: JOIN i agregacja",
        prompt=(
            "Baza SQLite ma tabele:\n"
            "`klienci(id, imie, miasto)` oraz `zamowienia(id, klient_id, kwota, data)`.\n"
            "Napisz JEDNO zapytanie zwracające `imie` i `suma` (suma kwot zamówień) dla klientów, "
            "którzy mają co najmniej 2 zamówienia. Posortuj malejąco po `suma`.\n"
            "Zwróć tylko SQL w bloku ```sql."
        ),
        max_tokens=500, kind="sql",
        sql_required_columns={0: "imie", 1: "suma"},
        sql_setup="""
CREATE TABLE klienci (id INTEGER PRIMARY KEY, imie TEXT, miasto TEXT);
CREATE TABLE zamowienia (id INTEGER PRIMARY KEY, klient_id INTEGER, kwota REAL, data TEXT);
-- Kwalifikujące się osoby współdzielą imię lub miasto; ranking sum to id 4, 5, 1.
INSERT INTO klienci VALUES (1,'Ala','Poznań'),(3,'Cyd','Gdańsk'),(4,'Ala','Warszawa'),(5,'Bob','Warszawa');
INSERT INTO zamowienia VALUES
 (1,4,100,'2024-01-01'),(2,4,250,'2024-02-01'),(3,5,50,'2024-01-05'),
 (4,4,30,'2024-03-01'),(5,5,70,'2024-04-01'),(6,3,500,'2024-05-01'),
 (7,1,10,'2024-06-01'),(8,1,5,'2024-06-02');
""",
        sql_expected=[("Ala", 380.0), ("Bob", 120.0), ("Ala", 15.0)],
        solution="SELECT k.imie, SUM(z.kwota) AS suma\nFROM klienci k JOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.id, k.imie HAVING COUNT(*) >= 2\nORDER BY suma DESC;",
        expect="""SELECT k.imie, SUM(z.kwota) AS suma
FROM klienci k JOIN zamowienia z ON z.klient_id = k.id
GROUP BY k.id, k.imie HAVING COUNT(*) >= 2
ORDER BY suma DESC;""",
    )
]


def fill() -> None:
    register(_T)
