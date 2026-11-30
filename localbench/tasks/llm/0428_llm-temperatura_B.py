# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-temperatura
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""llm-temperatura — LLM: temperatura i top-p

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-temperatura", domain="llm", level=1, lang="pl", title="LLM: temperatura i top-p",
         prompt=("Czym różni się `temperature` od `top_p` w próbkowaniu tokenów? Kiedy ustawić temperature=0? "
                 "Maksymalnie 3 zdania."),
         max_tokens=700,
         evaluator=kw([("temperatura skaluje", ["skaluje", "logit", "rozkład", "rozkad", "ostrość", "ostrosc", "spłaszcza", "splaszcza"]),
                       ("top-p obcina", ["obcina", "ogon", "najbardziej prawdopodobn", "dystrybuant", "cumulative", "nucleus"]),
                       ("temp 0 deterministyczne", ["temperature=0", "temperature = 0", "temp 0", "temp=0",
                                                    "determinist", "greedy", "zachłann", "zachłan", "powtarzaln"])]),
         expect="Temperatura skaluje logity (dzieli przez T) i zmienia ostrość rozkładu; top-p obcina ogon do "
                "zbioru o skumulowanym prawdopodobieństwie p. temperature=0 = greedy/deterministyczne.")
]


def fill() -> None:
    register(_T)
