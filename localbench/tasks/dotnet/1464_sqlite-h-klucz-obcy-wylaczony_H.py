# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-h-klucz-obcy-wylaczony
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
"""sqlite-h-klucz-obcy-wylaczony — SQLite: znaleźć sieroty po niewymuszonym kluczu obcym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="sqlite-h-klucz-obcy-wylaczony", domain="sqlite", kind="sql", level=4,
             tags=["edge"],
             title="SQLite: znaleźć sieroty po niewymuszonym kluczu obcym",
             prompt=(
                 "Powiazania sa zadeklarowane, ale egzekwowanie wylaczone, wiec w bazie zostaly "
                 "wiersze wskazujace na nieistniejacego rodzica. Wypisz `id` wierszy z tabeli "
                 "`dziecko`, ktore maja ustawione `rodzic_id`, ale nie ma takiego `id` w tabeli "
                 "`rodzic`. Posortuj rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=600,
             sql_setup="""
CREATE TABLE rodzic (id INTEGER PRIMARY KEY, nazwa TEXT);
CREATE TABLE dziecko (id INTEGER PRIMARY KEY, rodzic_id INTEGER REFERENCES rodzic(id), nazwa TEXT);
INSERT INTO rodzic VALUES (1,'A'),(2,'B');
INSERT INTO dziecko VALUES (1,1,'x'),(2,2,'y'),(3,99,'sierota'),(4,NULL,'bez rodzica');
""",
             sql_expected=[(3,)],
             sql_ordered=True,
             # Kilka sierot w odwrotnej kolejności, także z id mniejszym niż najwyższy rodzic.
             sql_fixtures=(("""
CREATE TABLE rodzic (id INT PRIMARY KEY, nazwa TEXT);
CREATE TABLE dziecko (id INT PRIMARY KEY, rodzic_id INT, nazwa TEXT);
INSERT INTO rodzic VALUES (5,'A'),(1,'B');
INSERT INTO dziecko VALUES (12,3,'x'),(7,5,'y'),(9,8,'z'),(4,NULL,'w'),(2,20,'v'),(3,1,'u');
""", [(2,), (9,), (12,)]),),
             expect="SELECT d.id FROM dziecko d WHERE d.rodzic_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM rodzic r WHERE r.id = d.rodzic_id) ORDER BY d.id;",
             solution="SELECT d.id FROM dziecko d WHERE d.rodzic_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM rodzic r WHERE r.id = d.rodzic_id) ORDER BY d.id")
]


def fill() -> None:
    register(_T)
