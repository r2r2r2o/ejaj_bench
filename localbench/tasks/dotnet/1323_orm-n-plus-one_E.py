# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-n-plus-one
# verifier_kind=rubric_judge
# execution_requirement=none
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""orm-n-plus-one — ORM: problem N+1 — rozpoznanie i naprawa

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-n-plus-one", domain="orm", kind="text", level=2,
             tags=["statyczna"],
             title="ORM: problem N+1 — rozpoznanie i naprawa",
             prompt=("Zapytanie pobiera 100 zamówień, a potem dla każdego osobno jego klienta. "
                     "Jak nazywa się ten problem, jak go rozpoznać w logach i jak naprawić "
                     "(dwa sposoby)?"),
             max_tokens=1000,
             evaluator=must_have([
                 [["n+1", "n + 1"]],
                 [["lazy", "lazy loading", "leniw"]],
                 [["eager", "join", "include", "fetch", "wczytaj"]],
                 [["log", "sql", "profil", "zapytan"]],
             ]),
             expect="To N+1: 1 zapytanie o listę + N zapytań o powiązany obiekt (typowo lazy loading). "
                    "Widać to w logu SQL — setki takich samych zapytań z różnym id. Naprawa: eager "
                    "loading (`Include`/JOIN FETCH) albo projekcja w jednym zapytaniu.",
             solution="N+1: jedno zapytanie na listę i N na powiązania (lazy loading). Rozpoznanie: "
                      "profil/log SQL pokazuje powtarzalne zapytania po id. Naprawa: eager loading "
                      "(Include / JOIN FETCH) lub projekcja DTO jednym zapytaniem.")
]


def fill() -> None:
    register(_T)
