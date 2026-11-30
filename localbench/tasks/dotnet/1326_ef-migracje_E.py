# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-migracje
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""ef-migracje — EF Core: migracje i praca zespołowa

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-migracje", domain="entityframework", kind="text", level=2,
             tags=["statyczna"],
             title="EF Core: migracje i praca zespołowa",
             prompt=("Opisz polecenia EF Core do utworzenia i zastosowania migracji oraz wyjaśnij, "
                     "dlaczego migracje z dwóch gałęzi potrafią się „zderzyć” i jak temu zaradzić."),
             max_tokens=1000,
             evaluator=must_have([
                 [["add-migration", "dotnet ef migrations add"]],
                 [["database update", "dotnet ef database update"]],
                 [["snapshot", "designer", "model snapshot"]],
                 [["konflikt", "merge", "zderz", "branch", "galezi", "gałęzi"]],
             ]),
             expect="`dotnet ef migrations add Nazwa` tworzy migrację i aktualizuje snapshot modelu; "
                    "`dotnet ef database update` ją stosuje. Konflikty biorą się z pliku snapshotu i "
                    "kolejności migracji — przy pracy zespołowej warto generować migracje często i "
                    "scalać snapshot, a nie ręcznie edytować pliki migracji.",
             solution="dotnet ef migrations add Nazwa → nowa migracja + aktualizacja snapshotu. "
                      "dotnet ef database update → zastosowanie. Konflikt: dwa branche zmieniają "
                      "snapshot i numerację — scalaj często, generuj migracje tuż przed PR i nie "
                      "edytuj wygenerowanych plików ręcznie.")
]


def fill() -> None:
    register(_T)
