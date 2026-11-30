# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-sum-2-kostki
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""prob-sum-2-kostki — Prawdopodobieństwo: suma dwóch kostek

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set
from localbench.tasks._internal.probability_notation import accept_latex_fraction

_T: list[Task] = [
    Task(key="prob-sum-2-kostki", domain="prawdopodobienstwo", level=1, lang="pl",
         title="Prawdopodobieństwo: suma dwóch kostek",
         prompt=("Rzucamy dwiema kostkami. Ile wynosi prawdopodobieństwo, że suma oczek wyniesie 8? "
                 "Format: `P = <liczba>` (ułamek lub liczba)."),
         max_tokens=350,
         evaluator=accept_latex_fraction(prob_set([5 / 36], ["5/36"])),
         expect="P = 5/36 ≈ 0,1389 — sprzyjające pary: (2,6), (3,5), (4,4), (5,3), (6,2).")
]


def fill() -> None:
    register(_T)
