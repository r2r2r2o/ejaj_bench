# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-generate-series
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
"""pg-generate-series — PostgreSQL: generate_series i filtr

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="pg-generate-series", domain="postgres", kind="postgres", level=2,
             title="PostgreSQL: generate_series i filtr",
             prompt=("Wypisz liczby parzyste z zakresu 1–10 włącznie, każdą w osobnym wierszu, "
                     "w kolumnie `n`, rosnąco. Skorzystaj z `generate_series`. Wynik to 5 wierszy."),
             max_tokens=300,
             sql_setup="",
             pg_require_series=True,
             sql_required_columns={0: "n"},
             sql_expected=[(2,), (4,), (6,), (8,), (10,)],
             expect="SELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n;",
             solution="SELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n")
]


def fill() -> None:
    register(_T)
