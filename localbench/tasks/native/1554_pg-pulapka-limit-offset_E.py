# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-pulapka-limit-offset
# verifier_kind=exec
# execution_requirement=always
# capability_group=bazy_orm
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""pg-pulapka-limit-offset — PostgreSQL: pułapka LIMIT bez ORDER BY

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

SKLEP_SETUP = """
CREATE TABLE klienci (
    id      int PRIMARY KEY,
    imie    text NOT NULL,
    miasto  text
);
CREATE TABLE zamowienia (
    id         int PRIMARY KEY,
    klient_id  int REFERENCES klienci(id),
    kwota      numeric(10,2) NOT NULL,
    data       date NOT NULL
);
INSERT INTO klienci VALUES (1,'Ala','Warszawa'), (2,'Bob','Kraków'), (3,'Cyril',NULL);
INSERT INTO zamowienia VALUES
    (10, 1, 100.00, '2026-01-05'),
    (11, 1, 250.00, '2026-02-10'),
    (12, 2,  50.00, '2026-02-11'),
    (13, 2, 400.00, '2026-03-01');
"""

_T: list[Task] = [
    Task(key="pg-pulapka-limit-offset", domain="postgres", kind="postgres", level=2,
             tags=["edge"],
             title="PostgreSQL: pułapka LIMIT bez ORDER BY",
             prompt=("Chcesz „3 najdroższe zamówienia”. Kolega napisał "
                     "`SELECT id, kwota FROM zamowienia LIMIT 3`. Wyjaśnij jednym zdaniem, dlaczego "
                     "to nie gwarantuje najdroższych, i podaj poprawne zapytanie zwracające 3 wiersze. "
                     "Zwróć samo zapytanie SQL (z ORDER BY DESC)."),
             max_tokens=400,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(13, 400.00), (11, 250.00), (10, 100.00)],
             expect="LIMIT bez ORDER BY zwraca dowolne wiersze (kolejność nieokreślona). "
                    "Poprawnie: SELECT id, kwota FROM zamowienia ORDER BY kwota DESC LIMIT 3;",
             solution="SELECT id, kwota FROM zamowienia ORDER BY kwota DESC LIMIT 3")
]


def fill() -> None:
    register(_T)
