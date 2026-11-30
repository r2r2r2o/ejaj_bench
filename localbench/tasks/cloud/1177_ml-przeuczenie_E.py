# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-przeuczenie
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""ml-przeuczenie — ML: przeuczenie i jak je rozpoznać

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ml-przeuczenie", domain="ml", level=2, tags=STATIC,
             title="ML: przeuczenie i jak je rozpoznać",
             prompt=("Co to jest przeuczenie (overfitting)? Jak je rozpoznać po metrykach i jak "
                     "mu zapobiec?"),
             max_tokens=900,
             evaluator=must_have([["trening", "train"], ["walidac", "test", "walidacyj"],
                                  ["regularyzac", "dropout", "wczesn", "augmentac",
                                   "wiecej danych"]]),
             expect="Model uczy się szumu z treningu: błąd treningowy bardzo niski, walidacyjny "
                    "wysoki. Zapobieganie: regularyzacja (L1/L2, dropout), wcześniejsze "
                    "zatrzymanie, augmentacja, więcej danych, prostszy model.")
]


def fill() -> None:
    register(_T)
