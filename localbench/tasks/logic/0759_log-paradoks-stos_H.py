# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-paradoks-stos
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""log-paradoks-stos — Logika: paradoks stosu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="log-paradoks-stos", domain="logika", level=4, lang="pl", tags=["edge"],
         title="Logika: paradoks stosu",
         prompt=("Wyjaśnij paradoks stosu (sorites) w 3 zdaniach: gdzie leży błąd rozumowania i jak nazywa "
                 "się to zjawisko?"),
         max_tokens=400,
         evaluator=must_have([["dodanie jednego ziarna", "dodanie ziarna", "dodawanie ziarna", "tolerancj"],
                              ["nieostr", "rozmyt", "fuzzy", "graniczn"],
                              ["sorites", "stos"]]),
         expect="Sorites: bezwarunkowe założenie, że dodanie jednego ziarna nigdy nie zmienia statusu stosu, prowadzi do paradoksu; predykat jest nieostry.")
]


def fill() -> None:
    register(_T)
