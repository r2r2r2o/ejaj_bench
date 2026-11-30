# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-precision-recall
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""ml-precision-recall — ML: precyzja vs czułość

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ml-precision-recall", domain="ml", level=3, tags=STATIC,
             title="ML: precyzja vs czułość",
             prompt=("Czym różni się precyzja od czułości (recall)? Podaj przykład zadania, gdzie "
                     "ważniejsza jest czułość, i takie, gdzie precyzja."),
             max_tokens=350,
             evaluator=must_have([["precyzj", "precision"], ["czulosc", "recall"],
                                  ["falszywie dodatni", "false positive", "falszywie ujemny",
                                   "false negative", "fp", "fn"]]),
             expect="Precyzja = TP/(TP+FP) (jak wiele ze zgłoszonych to prawda), czułość = "
                    "TP/(TP+FN) (jak wiele z prawdziwych wykryto). Czułość ważna w diagnostyce "
                    "(nie przeoczyć choroby), precyzja w filtrach spamu (nie wyrzucać ważnych "
                    "maili).")
]


def fill() -> None:
    register(_T)
