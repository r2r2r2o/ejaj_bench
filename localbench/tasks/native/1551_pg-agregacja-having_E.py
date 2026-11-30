# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-agregacja-having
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
"""pg-agregacja-having — PostgreSQL: GROUP BY + HAVING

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
    Task(key="pg-agregacja-having", domain="postgres", kind="postgres", level=2,
             title="PostgreSQL: GROUP BY + HAVING",
             prompt=("W tabelach `klienci(id, imie)` i `zamowienia(klient_id, kwota)` "
                     "`klienci.id` jest kluczem głównym, a `zamowienia.klient_id` wskazuje na "
                     "`klienci.id`; imiona mogą się powtarzać. Dla każdego klienta osobno wypisz "
                     "`imie` oraz sumę kwot zamówień, jeśli ta suma przekracza 200. Posortuj "
                     "wyniki malejąco po sumie. Kolumny wyniku: `imie`, `suma`."),
             max_tokens=400,
             sql_setup=SKLEP_SETUP + "\nINSERT INTO klienci VALUES (4, 'Ala', 'Lodz');\nINSERT INTO zamowienia VALUES (14, 4, 300.00, '2026-04-01');\n",
             sql_expected=[("Bob", 450.00), ("Ala", 350.00), ("Ala", 300.00)],
             expect="SELECT k.imie, sum(z.kwota) AS suma FROM klienci k "
                    "JOIN zamowienia z ON z.klient_id = k.id GROUP BY k.id, k.imie "
                    "HAVING sum(z.kwota) > 200 ORDER BY suma DESC;",
             solution="""
SELECT k.imie, sum(z.kwota) AS suma
FROM klienci k
JOIN zamowienia z ON z.klient_id = k.id
GROUP BY k.id, k.imie
HAVING sum(z.kwota) > 200
ORDER BY suma DESC
""")
]


def fill() -> None:
    register(_T)
