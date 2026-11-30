# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-partycjonowanie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""hurtownia-partycjonowanie — Hurtownia: partycjonowanie tabeli faktów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="hurtownia-partycjonowanie", domain="hurtownia", level=3, tags=STATIC,
             title="Hurtownia: partycjonowanie tabeli faktów",
             prompt=("Po co partycjonować dużą tabelę faktów i po jakiej kolumnie to robić? "
                     "Jakie są typowe pułapki?"),
             max_tokens=900,
             evaluator=must_have([["partycj"], ["dat", "dzien", "miesiac"],
                                  ["prune", "skanowan", "wycinan", "partition"]]),
             expect="Partycjonowanie po dacie (dzień/miesiąc) pozwala na partition pruning — "
                    "zapytania czytają tylko potrzebne partycje. Pułapki: zbyt drobne partycje "
                    "(overhead), partycjonowanie po kolumnie o wysokiej zmienności (np. ID) "
                    "i zapytania bez filtra po kolumnie partycjonowania.")
]


def fill() -> None:
    register(_T)
