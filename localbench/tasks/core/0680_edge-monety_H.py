# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-monety
# verifier_kind=structured
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1600,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=4e07408562bedb8b
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""edge-monety — Zagadka: 12 monet z podwójną wagą

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="edge-monety", domain="logika", level=4, lang="pl", tags=["edge"],
         title="Zagadka: 12 monet z podwójną wagą",
         prompt=("Masz 12 monet, jedna jest fałszywa (może być lżejsza ALBO cięższa). Ile ważeń na wadze "
                 "szalkowej wystarczy, by ją znaleźć i określić, czy jest lżejsza? Format: `Ważenia: <liczba>`."),
         max_tokens=400,
         evaluator=has_num(3, 1e-9, ["3", "ważen", "wazen"]),
         expect="3 ważenia (3³ = 27 > 24 możliwe przypadki: 12 monet × 2 kierunki).")
]


def fill() -> None:
    register(_T)
