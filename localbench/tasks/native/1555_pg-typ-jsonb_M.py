# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-typ-jsonb
# verifier_kind=exec
# execution_requirement=always
# capability_group=bazy_orm
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""pg-typ-jsonb — PostgreSQL: jsonb i operator ->>

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="pg-typ-jsonb", domain="postgres", kind="postgres", level=3,
             title="PostgreSQL: jsonb i operator ->>",
             prompt=("Tabela `zdarzenia(id int, dane jsonb)` z wierszem "
                     "`(1, '{\"typ\":\"login\",\"czas\":12}')`. Wypisz `typ` z JSON-a jako tekst "
                     "w kolumnie `typ` oraz `czas` jako liczbę całkowitą w kolumnie `czas`. "
                     "Jedna linia wyniku."),
             max_tokens=350,
             sql_setup="""
CREATE TABLE zdarzenia (id int, dane jsonb);
INSERT INTO zdarzenia VALUES (1, '{"typ":"login","czas":12}');
""",
             sql_expected=[("login", 12)],
             sql_required_columns={0: "typ", 1: "czas"},
             pg_required_types={0: (25, 1043), 1: (20, 21, 23)},
             expect="SELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia;",
             solution="SELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia")
]


def fill() -> None:
    register(_T)
