# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-levenshtein
# verifier_kind=structured
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1200,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=4e07408562bedb8b
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""alg-levenshtein — Algorytmy: odległość edycyjna

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="alg-levenshtein", domain="algorytmy", level=3, lang="pl",
         title="Algorytmy: odległość edycyjna",
         prompt=("Jaka jest odległość Levenshteina między `kitten` i `sitting` (wstawienie/usunięcie/zamiana "
                 "znaku = 1)? Format: `Odległość: <liczba>`."),
         max_tokens=300,
         evaluator=has_num(3, 1e-9, ["odległoś", "odleglos", "edycyjn"]),
         expect="Odległość: 3 (k→s, e→i, +g).")
]


def fill() -> None:
    register(_T)
