# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-lis-dlugosc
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
# forbidden_in_prompt_sha256=4b227777d4dd1fc6
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""alg-lis-dlugosc — Algorytmy: najdłuższy rosnący podciąg

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="alg-lis-dlugosc", domain="algorytmy", level=3, lang="pl",
         title="Algorytmy: najdłuższy rosnący podciąg",
         prompt=("Dla ciągu [10, 9, 2, 5, 3, 7, 101, 18] podaj długość najdłuższego ściśle rosnącego "
                 "podciągu. Format: `Długość: <liczba>`."),
         max_tokens=300,
         evaluator=has_num(4, 1e-9, ["długoś", "dlugos", "podciąg", "podciag"]),
         expect="Długość: 4 — np. 2, 3, 7, 101 (lub 2, 3, 7, 18).")
]


def fill() -> None:
    register(_T)
