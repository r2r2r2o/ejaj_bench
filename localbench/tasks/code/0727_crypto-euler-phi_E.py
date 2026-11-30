# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-euler-phi
# verifier_kind=structured
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1400,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=6b51d431df5d7f14
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""crypto-euler-phi — Kryptografia: funkcja Eulera φ

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="crypto-euler-phi", domain="kryptografia", level=2, lang="pl",
         title="Kryptografia: funkcja Eulera φ",
         prompt="Ile wynosi φ(36) (liczba liczb 1..36 względnie pierwszych z 36)? Format: `phi(36) = <liczba>`.",
         max_tokens=350,
         evaluator=has_num(12, 1e-9, ["phi", "φ"], require_leading=False),
         expect="phi(36) = 12 (36·(1−1/2)·(1−1/3)).")
]


def fill() -> None:
    register(_T)
