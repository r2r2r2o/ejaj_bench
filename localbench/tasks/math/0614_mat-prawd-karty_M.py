# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-prawd-karty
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
"""mat-prawd-karty — Matematyka: prawdopodobieństwo z kart

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import frac_or_dec
from localbench.tasks._internal.labelled_probability import labelled_probability

_T: list[Task] = [
    Task(key="mat-prawd-karty", domain="matematyka", level=3, lang="pl", title="Matematyka: prawdopodobieństwo z kart",
         prompt=("Z talii 52 kart losujemy jedną. Jakie jest prawdopodobienstwo, że będzie to kier lub figura? "
                 "Podaj ułamek. Format: `P = <ułamek>`."),
         max_tokens=400,
          evaluator=labelled_probability(frac_or_dec([22 / 52, 11 / 26], ["22/52", "11/26"], tol=0.01),
                                         Fraction(11, 26), exact_only=True),
         expect="P = 22/52 = 11/26 (13 kierów + 12 figur − 3 figury w kierach).")
]


def fill() -> None:
    register(_T)
