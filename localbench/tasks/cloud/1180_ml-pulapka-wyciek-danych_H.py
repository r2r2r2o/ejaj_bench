# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-pulapka-wyciek-danych
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""ml-pulapka-wyciek-danych — Pułapka ML: wyciek danych

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ml-pulapka-wyciek-danych", domain="ml", level=4, tags=STATIC + ["edge"],
             title="Pułapka ML: wyciek danych",
             prompt=("Model ma 99% trafności na walidacji, a na produkcji 60%. Podaj dwie "
                     "najbardziej prawdopodobne przyczyny związane z danymi."),
             max_tokens=400,
             evaluator=must_have([["wyciek", "leak"], ["trening", "train"],
                                  ["cecha", "feature", "przyszlosc", "target"]]),
             expect="1) Wyciek danych: w cechach znalazła się informacja z celu lub z przyszłości "
                    "(np. pole wypełniane po zdarzeniu). 2) Przesunięcie rozkładu: dane "
                    "produkcyjne różnią się od treningowych (drift), albo walidacja nie była "
                    "odseparowana czasowo.")
]


def fill() -> None:
    register(_T)
