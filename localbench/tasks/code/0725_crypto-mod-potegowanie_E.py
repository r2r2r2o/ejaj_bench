# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-mod-potegowanie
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
# forbidden_in_prompt_sha256=6b86b273ff34fce1
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""crypto-mod-potegowanie — Kryptografia: potęgowanie modularne

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="crypto-mod-potegowanie", domain="kryptografia", level=2, lang="pl",
         title="Kryptografia: potęgowanie modularne",
         prompt="Oblicz 2¹² mod 13. Format: `Wynik: <liczba>`.",
         max_tokens=350,
         evaluator=has_num(1, 1e-9, ["wynik", "mod"]),
         expect="Wynik: 1 (2¹² = 4096 = 315·13 + 1).")
]


def fill() -> None:
    register(_T)
