# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-rozklad-dwumianowy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""stat-rozklad-dwumianowy — Prawdopodobieństwo: rozkład dwumianowy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import frac_or_dec
from localbench.tasks._internal.labelled_probability import labelled_probability
from localbench.tasks._internal.probability_notation import accept_latex_fraction

_T: list[Task] = [
    Task(key="stat-rozklad-dwumianowy", domain="prawdopodobienstwo", level=3, lang="pl",
         title="Prawdopodobieństwo: rozkład dwumianowy",
         prompt=("Rzucamy 4 razy monetą. Jakie jest prawdopodobienstwo dokładnie 3 orłów? Podaj ułamek. "
                 "Format: `P = <ułamek>`."),
         max_tokens=300,
         # Jeden wynik przy `P =` (karta 144 core-v1).
         evaluator=labelled_probability(accept_latex_fraction(frac_or_dec([0.25], ["1/4", "4/16"], tol=0.01)),
                                        Fraction(1, 4)),
         expect="P = 4/16 = 1/4 (C(4,3)/2⁴).")
]


def fill() -> None:
    register(_T)
