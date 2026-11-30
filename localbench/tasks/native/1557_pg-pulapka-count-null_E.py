# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-pulapka-count-null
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
"""pg-pulapka-count-null — PostgreSQL: count(*) vs count(kolumna)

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
    Task(key="pg-pulapka-count-null", domain="postgres", kind="postgres", level=2,
             tags=["edge"],
             title="PostgreSQL: count(*) vs count(kolumna)",
             prompt=("W tabeli `klienci(id, imie, miasto)` jeden wiersz ma `miasto = NULL`. "
                     "Wypisz jedną linię z dwiema kolumnami: `wszyscy` = liczba wszystkich klientów "
                     "oraz `z_miastem` = liczba klientów mających niepuste miasto."),
             max_tokens=300,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(3, 2)],
             expect="SELECT count(*) AS wszyscy, count(miasto) AS z_miastem FROM klienci;",
             solution="SELECT count(*) AS wszyscy, count(miasto) AS z_miastem FROM klienci")
]


def fill() -> None:
    register(_T)
