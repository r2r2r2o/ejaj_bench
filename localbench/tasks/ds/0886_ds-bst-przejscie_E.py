# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-bst-przejscie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-bst-przejscie — Struktury: BST — przejście pre-order

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.shard06_numeric import sequence

_T: list[Task] = [
    Task(key="ds-bst-przejscie", domain="struktury_danych", level=2, lang="pl",
         title="Struktury: BST — przejście pre-order",
         prompt=("Budujesz BST wstawiając kolejno 50, 30, 70, 20, 40, 60, 80. Podaj przejście PRE-ORDER. "
                 "Format: `Pre-order: a, b, c, ...`."),
         max_tokens=300,
         evaluator=sequence("bst"),
         expect="Pre-order: 50, 30, 20, 40, 70, 60, 80 (korzeń, lewe poddrzewo, prawe).")
]


def fill() -> None:
    register(_T)
