# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-drzewo-pelne
# verifier_kind=structured
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e629fa6598d73276
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""ds-drzewo-pelne — Struktury: pełne drzewo binarne

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="ds-drzewo-pelne", domain="struktury_danych", level=2, lang="pl",
         title="Struktury: pełne drzewo binarne",
         prompt=("Ile węzłów ma drzewo binarne o czterech poziomach, w którym wszystkie poziomy są całkowicie wypełnione (korzeń na poziomie 1)? "
                 "Format: `Węzły: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(15, 1e-9, ["węzł", "wezl", "poziom"]),
         expect="Węzły: 15 = 2⁴ − 1.")
]


def fill() -> None:
    register(_T)
