# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-crt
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
# forbidden_in_prompt_sha256=535fa30d7e25dd8a
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""crypto-crt — Kryptografia: chińskie twierdzenie o resztach

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="crypto-crt", domain="kryptografia", level=3, lang="pl",
         title="Kryptografia: chińskie twierdzenie o resztach",
         prompt=("Znajdź najmniejszą nieujemną liczbę x taką, że x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7). "
                 "Format: `x = <liczba>`."),
         max_tokens=400,
         evaluator=has_num(23, 1e-9, ["x"]),
         expect="x = 23 (23 mod 3 = 2, mod 5 = 3, mod 7 = 2).")
]


def fill() -> None:
    register(_T)
