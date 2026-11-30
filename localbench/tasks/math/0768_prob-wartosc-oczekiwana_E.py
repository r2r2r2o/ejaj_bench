# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-wartosc-oczekiwana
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
"""prob-wartosc-oczekiwana — Prawdopodobieństwo: wartość oczekiwana i wariancja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import labeled_pair_guard, prob_set

_T: list[Task] = [
    Task(key="prob-wartosc-oczekiwana", domain="prawdopodobienstwo", level=2, lang="pl",
         title="Prawdopodobieństwo: wartość oczekiwana i wariancja",
         prompt=("Rzucamy sześcienną kostką. Podaj wartość oczekiwaną E(X) i wariancję Var(X). "
                 "Format: `E = X, Var = Y`."),
         max_tokens=400,
         evaluator=labeled_pair_guard(
             [(r"(?:E\s*\(\s*X\s*\)|warto[sś]c\s+oczekiwan\w*|\bE\b)", 3.5, 0.01),
              (r"(?:Var\s*\(\s*X\s*\)|wariancj\w*|\bVar\b)", 35 / 12, 0.01)],
             prob_set([3.5, 35 / 12], [None, "35/12"])),
         expect="E = 3,5 (21/6), Var = 35/12 ≈ 2,9167.")
]


def fill() -> None:
    register(_T)
