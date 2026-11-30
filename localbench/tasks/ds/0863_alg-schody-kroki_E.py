# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-schody-kroki
# verifier_kind=structured
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1600,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=cd70bea023f752a0
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""alg-schody-kroki — Algorytmy: dynamiczne programowanie (schody)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="alg-schody-kroki", domain="algorytmy", level=2, lang="pl",
         title="Algorytmy: dynamiczne programowanie (schody)",
         prompt=("Ile jest sposobów wejścia po 10 schodkach, jeśli można wchodzić po 1 lub 2 stopnie? "
                 "Format: `Sposoby: <liczba>`."),
         max_tokens=400,
         evaluator=has_num(89, 1e-9, ["sposob", "fibonacc"]),
         expect="Sposoby: 89 (ciąg Fibonacciego: f(10) = 89 dla f(1)=1, f(2)=2).")
]


def fill() -> None:
    register(_T)
