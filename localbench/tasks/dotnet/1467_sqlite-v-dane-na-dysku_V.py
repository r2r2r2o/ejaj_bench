# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-v-dane-na-dysku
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
"""sqlite-v-dane-na-dysku — SQLite: różnice między dwiema wersjami tabeli

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-v-dane-na-dysku", sql_ordered=True, domain="sqlite", kind="sql", level=5,
             title="SQLite: różnice między dwiema wersjami tabeli",
             prompt=(
                 "Przed migracja dane skopiowano do tabeli `osoby_nowe`; teraz trzeba sprawdzic, "
                 "co sie nie zgadza. Wypisz `id` i `imie` wierszy, ktore sa w `osoby_stare`, a "
                 "brak ich w `osoby_nowe` (porownuj obie kolumny naraz), albo ktore wystepuja w "
                 "obu tabelach, ale z innym `imie`. Posortuj rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE osoby_stare (id INTEGER PRIMARY KEY, imie TEXT);
CREATE TABLE osoby_nowe (id INTEGER PRIMARY KEY, imie TEXT);
INSERT INTO osoby_stare VALUES (1,'Ala'),(2,'Bob'),(3,'Cyril'),(4,'Dana');
INSERT INTO osoby_nowe VALUES (1,'Ala'),(2,'Robert'),(4,'Dana');
""",
             sql_expected=[(2, "Bob"), (3, "Cyril")],
             # Zamienione imiona, wiersz tylko w nowej tabeli i odwrotna kolejność zapisu.
             sql_fixtures=(("""
CREATE TABLE osoby_stare (id INT, imie TEXT);
CREATE TABLE osoby_nowe (id INT, imie TEXT);
INSERT INTO osoby_stare VALUES (8,'Ewa'),(5,'Jan'),(3,'Ola'),(1,'Ala'),(2,'Bob');
INSERT INTO osoby_nowe VALUES (1,'Bob'),(2,'Ala'),(5,'Jan'),(9,'Iga'),(3,'Ola');
""", [(1, "Ala"), (2, "Bob"), (8, "Ewa")]),),
             expect="SELECT id, imie FROM osoby_stare EXCEPT SELECT id, imie FROM osoby_nowe ORDER BY id;",
             solution="SELECT id, imie FROM osoby_stare EXCEPT SELECT id, imie FROM osoby_nowe ORDER BY id")
]


def fill() -> None:
    register(_T)
