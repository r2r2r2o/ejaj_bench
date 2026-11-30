# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-uwaga
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""llm-uwaga — LLM: attention i złożoność

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-uwaga", domain="llm", level=3, lang="pl", title="LLM: attention i złożoność",
         prompt=("Dlaczego mechanizm self-attention ma złożoność O(n²) względem długości sekwencji i co robi "
                 "FlashAttention? Jedno zdanie na każdy punkt."),
         max_tokens=450,
         evaluator=kw([("n^2", ["n²", "n^2", "kwadrat", "par", "każdy z każdym", "kazdy z kazdym", "parow"]),
                       ("pamięć", ["pamięc", "pamiec", "macierz", "attention matrix", "materializ"]),
                       ("flashattention", ["błysk", "flash", "sram", "tiling", "kafelk", "io-aware", "nie materializuje"])]),
         expect="Każdy token porównywany z każdym, więc macierz uwagi ma n² elementów (czas i pamięć). "
                "FlashAttention liczy attention w kaflach (tiling), trzymając bloki w SRAM, i nie materializuje "
                "pełnej macierzy n² w HBM.")
]


def fill() -> None:
    register(_T)
