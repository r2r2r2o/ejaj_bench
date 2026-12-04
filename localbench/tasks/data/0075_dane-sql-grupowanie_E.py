# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-sql-grupowanie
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
"""dane-sql-grupowanie — SQL: GROUP BY z filtrem HAVING

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="dane-sql-grupowanie", sql_ordered=True, domain="dane", level=2, lang="pl",
        title="SQL: GROUP BY z filtrem HAVING",
        prompt=(
            "Tabele: `klienci(id, imie, miasto)` i `zamowienia(id, klient_id, kwota, data)`.\n"
            "Napisz zapytanie zwracające `miasto` i `liczba_zamowien` (liczba zamówień w mieście) "
            "tylko dla miast z więcej niż 2 zamówieniami. Posortuj po `liczba_zamowien` malejąco.\n"
            "Zwróć tylko SQL w bloku ```sql."
        ),
        max_tokens=500, kind="sql",
        sql_required_columns={0: "miasto", 1: "liczba_zamowien"},
        sql_setup="""
CREATE TABLE klienci (id INTEGER PRIMARY KEY, imie TEXT, miasto TEXT);
CREATE TABLE zamowienia (id INTEGER PRIMARY KEY, klient_id INTEGER, kwota REAL, data TEXT);
-- Ranking miast nie pokrywa się z kolejnością alfabetyczną w żadną stronę.
INSERT INTO klienci VALUES
 (1,'Ala','Warszawa'),(2,'Bob','Kraków'),(3,'Cyd','Gdańsk'),(4,'Dan','Warszawa'),(5,'Ewa','Łódź');
INSERT INTO zamowienia VALUES
 (1,1,100,'2024-01-01'),(2,1,250,'2024-02-01'),(3,2,50,'2024-01-05'),
 (4,4,30,'2024-03-01'),(5,2,70,'2024-04-01'),(6,3,500,'2024-05-01'),
 (7,2,60,'2024-06-01'),(8,2,80,'2024-06-02'),(9,3,5,'2024-06-03'),
 (10,2,40,'2024-07-01'),(11,4,15,'2024-07-02'),(12,3,25,'2024-07-03'),
 (13,5,8,'2024-07-04'),(14,5,18,'2024-07-05');
""",
        sql_expected=[("Kraków", 5), ("Warszawa", 4), ("Gdańsk", 3)],
        solution="SELECT k.miasto, COUNT(*) AS liczba_zamowien\nFROM klienci k JOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.miasto HAVING COUNT(*) > 2\nORDER BY liczba_zamowien DESC;",
        expect="""SELECT k.miasto, COUNT(*) AS liczba_zamowien
FROM klienci k JOIN zamowienia z ON z.klient_id = k.id
GROUP BY k.miasto HAVING COUNT(*) > 2
ORDER BY liczba_zamowien DESC;""",
    )
]


def fill() -> None:
    register(_T)
