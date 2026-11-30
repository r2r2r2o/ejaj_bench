# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-rozkład-dwumianowy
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
"""prob-rozkład-dwumianowy — Prawdopodobieństwo: rozkład dwumianowy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-rozkład-dwumianowy", domain="prawdopodobienstwo", level=3, lang="pl",
         title="Prawdopodobieństwo: rozkład dwumianowy",
         prompt=("Rzucasz monetą 5 razy. Ile wynosi prawdopodobieństwo dokładnie 2 orłów? "
                 "Format: `P = <liczba>`."),
         max_tokens=400,
         evaluator=prob_set([10 / 32], ["10/32", "5/16"]),
         expect="P = 10/32 = 5/16 = 0,3125 — rozkład dwumianowy: C(5,2)/2⁵.")
]


def fill() -> None:
    register(_T)
