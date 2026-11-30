# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-llm-definicja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""basic-llm-definicja — LLM: co to jest

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-llm-definicja", domain="llm", level=1, lang="pl", title="LLM: co to jest",
         prompt=("Czym jest LLM (large language model)? Wyjaśnij w jednym-dwóch zdaniach, jak się go trenuje "
                 "(następny token)."),
         max_tokens=250, evaluator=kw([("duży model", ["duż", "duz", "milion", "miliard", "parametr"]),
                                        ("następny token", ["następn", "nastepn", "kolejn", "przewiduj", "predykcj", "probabilist"])]),
         expect="Duży model językowy: sieć neuronowa (transformer) z wieloma parametrami, trenowana na "
                "przewidywanie kolejnego tokenu w tekście.")
]


def fill() -> None:
    register(_T)
