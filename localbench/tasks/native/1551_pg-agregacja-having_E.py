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
    Task(key="pg-agregacja-having", domain="postgres", kind="postgres", difficulty=2,
             title="PostgreSQL: GROUP BY + HAVING",
             prompt=("W tabelach `klienci` i `zamowienia(klient_id, kwota)` wypisz `imie` oraz sumę "
                     "kwot zamówień dla klientów, których suma przekracza 200, posortowane malejąco "
                     "po sumie. Kolumny wyniku: `imie`, `suma`."),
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
