# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-bayes-maszyny
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""prob-bayes-maszyny — Prawdopodobieństwo: Bayes w produkcji

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set
from localbench.tasks._internal.labelled_probability import labelled_probability

_T: list[Task] = [
    Task(key="prob-bayes-maszyny", domain="prawdopodobienstwo", level=3, lang="pl",
         title="Prawdopodobieństwo: Bayes w produkcji",
         prompt=("Maszyna A robi 60% części z 1% braków, maszyna B 40% z 5% braków. Wybrana część jest wadliwa. "
                 "Jakie jest prawdopodobieństwo, że pochodzi z maszyny B? Format: `P(B|wadliwa) = <liczba>`."),
         max_tokens=550,
         # F0426: 0,006 + 0,02 = 0,026 (nie 0,032); 0,02/0,026 = 10/13.
         # Jeden wynik przy `P(B|wadliwa) =` (karta 128 core-v1).
         evaluator=labelled_probability(prob_set([10 / 13], ["10/13"]), Fraction(10, 13),
                                        label=r'\bp\s*\(\s*b\s*\|\s*wadliw\w*\s*\)'),
         expect="P = 10/13 ≈ 0,7692 (0,4·0,05 / (0,6·0,01 + 0,4·0,05) = 0,02/0,026).")
]


def fill() -> None:
    register(_T)
