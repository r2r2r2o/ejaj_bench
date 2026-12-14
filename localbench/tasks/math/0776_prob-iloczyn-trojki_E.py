# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-iloczyn-trojki
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""prob-iloczyn-trojki — Prawdopodobieństwo: trzy niezależne zdarzenia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set
from localbench.tasks._internal.labelled_probability import labelled_probability

_T: list[Task] = [
    Task(key="prob-iloczyn-trojki", domain="prawdopodobienstwo", level=2, lang="pl",
         title="Prawdopodobieństwo: trzy niezależne zdarzenia",
         prompt=("Trzy niezależne rzuty monetą. Ile wynosi prawdopodobieństwo trzech orłów pod rząd? "
                 "Format: `P = <ułamek>`."),
         max_tokens=250,
          evaluator=labelled_probability(prob_set([0.125], ["1/8"]), Fraction(1, 8), exact_only=True),
         expect="P = 1/8 (0,5³).")
]


def fill() -> None:
    register(_T)
