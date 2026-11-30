# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-stolica-francji
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=dc89e80368baa577
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""basic-stolica-francji — Wiedza: stolica Francji

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-stolica-francji", domain="wiedza", level=1, lang="pl", title="Wiedza: stolica Francji",
         prompt="Podaj stolicę Francji. Format: `Stolica: <nazwa>`.",
         max_tokens=150, evaluator=kw([("Paryż", ["paryż", "paryz", "paris"])]),
         expect="Stolica: Paryż.")
]


def fill() -> None:
    register(_T)
