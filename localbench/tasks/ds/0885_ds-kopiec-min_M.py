# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-kopiec-min
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-kopiec-min — Struktury: kopiec binarny (tablica)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.shard06_numeric import sequence

_T: list[Task] = [
    Task(key="ds-kopiec-min", domain="struktury_danych", level=3, lang="pl",
         title="Struktury: kopiec binarny (tablica)",
         prompt=("Do pustego kopca minimum wstawiasz kolejno 5, 3, 8, 1. Podaj reprezentację tablicową "
                 "kopca po wszystkich wstawieniach. Format: `Kopiec: [a, b, c, d]`."),
         max_tokens=400,
         evaluator=sequence("heap"),
         expect="Kopiec: [1, 3, 8, 5] — przy naprawie przez podnoszenie (bubble-up).")
]


def fill() -> None:
    register(_T)
