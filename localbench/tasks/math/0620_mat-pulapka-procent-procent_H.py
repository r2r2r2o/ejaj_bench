# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-pulapka-procent-procent
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=1da51b8d8ff98f6a
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-pulapka-procent-procent — Edge case: podwyżka i obniżka

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-pulapka-procent-procent", domain="matematyka", level=4, lang="pl", tags=["edge"],
         title="Edge case: podwyżka i obniżka",
         prompt=("Cenę podniesiono o 30%, a potem obniżono o 30%. Jaka jest cena końcowa względem początkowej? "
                 "Podaj procent. Format: `Cena: <liczba>% pierwotnej`."),
         max_tokens=350,
         evaluator=has_num(91, 0.01, ["91", "nie wróci", " straty", "9%"]),
         expect="91% pierwotnej (1,3 · 0,7 = 0,91) — czyli 9% straty.")
]


def fill() -> None:
    register(_T)
