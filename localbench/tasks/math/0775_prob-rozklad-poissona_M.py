# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-rozklad-poissona
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=4583af2b9144175a
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""prob-rozklad-poissona — Prawdopodobieństwo: rozkład Poissona

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="prob-rozklad-poissona", domain="prawdopodobienstwo", level=3, lang="pl",
         title="Prawdopodobieństwo: rozkład Poissona",
         prompt=("Liczba zgłoszeń na minutę ma rozkład Poissona z λ = 3. Ile wynosi P(X = 2)? Podaj z "
                 "dokładnością do 3 miejsc (e ≈ 2,71828). Format: `P = <liczba>`."),
         max_tokens=350,
         evaluator=has_num(0.224, 0.002, ["poisson", "e-3", "e^-3", "e⁻³", "λ", "lambda"]),
         expect="P = e⁻³·3²/2 ≈ 0,224.")
]


def fill() -> None:
    register(_T)
