# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-bayes-choroba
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
"""prob-bayes-choroba — Prawdopodobieństwo: twierdzenie Bayesa

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-bayes-choroba", domain="prawdopodobienstwo", level=3, lang="pl",
         title="Prawdopodobieństwo: twierdzenie Bayesa",
         prompt=("Choroba występuje u 1% populacji. Test wykrywa ją u 99% chorych i daje fałszywie dodatni "
                 "u 5% zdrowych. Pacjent ma wynik dodatni — jakie jest prawdopodobieństwo, że jest chory? "
                 "Format: `P(choroba|+) = <liczba lub ułamek>`."),
         max_tokens=550,
         evaluator=prob_set([1 / 6], ["1/6"]),
         expect="P = 1/6 ≈ 16,7% (0,01·0,99 / (0,01·0,99 + 0,99·0,05) = 0,0099/0,0594).")
]


def fill() -> None:
    register(_T)
