# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-kwantyzacja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""llm-kwantyzacja — LLM: kwantyzacja GGUF

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-kwantyzacja", domain="llm", level=2, lang="pl", title="LLM: kwantyzacja GGUF",
         prompt=("Porównaj Q4_K_M i Q8_0 w GGUF: co zyskujesz, co tracisz, kiedy wybrać który. "
                 "Podaj przybliżony rozmiar 7B w obu formatach."),
         max_tokens=600,
         evaluator=kw([("q4 mniejszy", ["mniejsz", "4 bit", "4-bit", "~4", "4.5", "4,5", "3.8", "3,8", "4 gb"]),
                       ("q8 większy/dokładniejszy", ["dokładn", "dokadn", "lepsz", "8 bit", "8-bit", "~8", "8.5", "7.1", "7,1", "7.7", "7,7", "8 gb"]),
                       ("rozmiar 7B", ["3.8", "3,8", "4.1", "4,1", "7.5", "7,5", "7.7", "7,7", "4 GB", "8 GB"])]),
         expect="Q4_K_M: ~3.8-4.1 GB dla 7B, szybszy, minimalne straty jakości. Q8_0: ~7.1-7.7 GB, praktycznie "
                "bezstratny, wolniejszy i więcej RAM. Q4 gdy brakuje pamięci; Q8 gdy jakość krytyczna.")
]


def fill() -> None:
    register(_T)
