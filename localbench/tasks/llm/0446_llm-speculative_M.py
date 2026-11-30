# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-speculative
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""llm-speculative — LLM: speculative decoding

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-speculative", domain="llm", level=3, lang="pl", title="LLM: speculative decoding",
         prompt=("Na czym polega speculative decoding? Kiedy przynosi zysk, a kiedy szkodzi? "
                 "Odpowiedź w maksymalnie 4 zdaniach."),
         max_tokens=400,
         evaluator=kw([("draft", ["draft", "projekt", "mały model", "maly model", "asysten", "spekul"]),
                       ("weryfikacja", ["weryfik", "sprawdz", "akcept", "odrzuc", "równolegle", "rownolegle"]),
                       ("zysk", ["zgodn", "podobn", "trafnoś", "trafnos", "akceptac"]),
                       ("strata", ["odrzucan", "niska trafnoś", "niska trafnos", "gorszy draft", "obciąż", "obciaz",
                                  "szkodzi", "nie opłaca", "nie oplaca", "mniej trafn", "słabo trafia"])]),
         expect="Mały model (draft) generuje kilka tokenów, a duży weryfikuje je jednym przejściem równolegle, "
                "akceptując zgodne. Zysk rośnie, gdy draft trafia (wysoka akceptacja, podobny rozkład). "
                "Szkodzi, gdy draft jest nietrafny (dużo odrzuceń, dodatkowy koszt) lub gdy wąskim gardłem "
                "jest pamięć, nie moc obliczeniowa.")
]


def fill() -> None:
    register(_T)
