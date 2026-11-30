# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-karty-as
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
"""prob-karty-as — Prawdopodobieństwo: co najmniej jeden as

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import prob_set

_T: list[Task] = [
    Task(key="prob-karty-as", domain="prawdopodobienstwo", level=2, lang="pl",
         title="Prawdopodobieństwo: co najmniej jeden as",
         prompt=("Losujesz 2 karty z talii 52 bez zwracania. Ile wynosi prawdopodobieństwo, że masz co "
                 "najmniej jednego asa? Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=prob_set([1 - 1128 / 1326], ["33/221"]),
         expect="P = 33/221 ≈ 0,1493 — liczone z dopełnienia: 1 − C(48,2)/C(52,2) = 1 − 1128/1326.")
]


def fill() -> None:
    register(_T)
