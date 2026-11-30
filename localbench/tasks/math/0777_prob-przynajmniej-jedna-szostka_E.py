# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-przynajmniej-jedna-szostka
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prob-przynajmniej-jedna-szostka — Prawdopodobieństwo: co najmniej jedna szóstka

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-przynajmniej-jedna-szostka", domain="prawdopodobienstwo", level=2, lang="pl",
         title="Prawdopodobieństwo: co najmniej jedna szóstka",
         prompt=("Rzucasz kostką 3 razy. Ile wynosi prawdopodobieństwo, że co najmniej raz wypadnie 6? "
                 "Format: `P = <ułamek>`."),
         max_tokens=700,
         evaluator=prob_set([91 / 216], ["91/216"]),
         expect="P = 91/216 ≈ 0,4213 — z dopełnienia: 1 − (5/6)³.")
]


def fill() -> None:
    register(_T)
