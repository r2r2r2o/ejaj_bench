# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-monty-hall
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prob-monty-hall — Prawdopodobieństwo: paradoks Monty'ego Halla

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-monty-hall", domain="prawdopodobienstwo", level=2, lang="pl",
         title="Prawdopodobieństwo: paradoks Monty'ego Halla",
         prompt=("Monty Hall: wybierasz bramkę 1, prowadzący otwiera bramkę 3 z kozą. Jeśli zmienisz wybór, "
                 "jakie jest prawdopodobieństwo wygranej auta? Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=prob_set([2 / 3], ["2/3"]),
         expect="P = 2/3 — prowadzący nie otwiera bramki z autem, więc zmiana podwaja szansę.")
]


def fill() -> None:
    register(_T)
