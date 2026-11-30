# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-ewaluacja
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
"""llm-ewaluacja — LLM: benchmarki i ich pułapki

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-ewaluacja", domain="llm", level=3, lang="pl", title="LLM: benchmarki i ich pułapki",
         prompt=("Dlaczego wyniki benchmarków LLM bywają zawyżone? Wymień 3 zjawiska (po jednym zdaniu każde) "
                 "i podaj, jak temu przeciwdziałać w domowym benchmarku."),
         max_tokens=500,
         evaluator=kw([("kontaminacja", ["kontaminac", "wyciek", "leak", "train", "treningu", "dane testowe"]),
                       ("overfit do formatu", ["overfit", "przeucz", "format", "prompt engineering", "few-shot"]),
                       ("dobór/zakres", ["dobór", "dobor", "selekcj", "cherry", "wybór", "wybor", "variance", "wariancj", "mała próba", "mala proba"]),
                       ("przeciwdziałanie", ["izolac", "śwież", "swiez", "nowe zadania", "prywatn", "held-out", "powtarzaj", "seed", "determinist"])]),
         expect="(1) Kontaminacja: zadania testowe były w danych treningowych; (2) overfitting do formatu promptu/"
                "few-shotów; (3) cherry-picking i wariancja przy małej próbie. Przeciwdziałanie: świeże/izolowane "
                "zadania, powtarzalne seeds i temperature 0, raportowanie wszystkich wyników, a nie najlepszych.")
]


def fill() -> None:
    register(_T)
