# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-window-function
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
"""pg-window-function — PostgreSQL: funkcja okna (narastająca suma)

Poziom M (middle). Plik wygenerowany w podziale P3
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
    Task(key="pg-window-function", domain="postgres", kind="postgres", level=3,
             title="PostgreSQL: funkcja okna (narastająca suma)",
             prompt=("Dla tabeli `zamowienia(id, kwota, data)` wypisz `id`, `kwota` oraz narastającą "
                     "sumę kwot (`suma_narastajaca`) w kolejności po `id`. Posortuj wynik po `id`."),
             max_tokens=700,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(10, 100.00, 100.00), (11, 250.00, 350.00),
                           (12, 50.00, 400.00), (13, 400.00, 800.00)],
             expect="SELECT id, kwota, sum(kwota) OVER (ORDER BY id) AS suma_narastajaca "
                    "FROM zamowienia ORDER BY id;",
             solution="""
SELECT id, kwota, sum(kwota) OVER (ORDER BY id) AS suma_narastajaca
FROM zamowienia
ORDER BY id
""")
]


def fill() -> None:
    register(_T)
