# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-liczenie-tokenow
# verifier_kind=structured
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1400,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=d59eced1ded07f84
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""llm-liczenie-tokenow — LLM: szacowanie kosztu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="llm-liczenie-tokenow", domain="llm", level=2, lang="pl", title="LLM: szacowanie kosztu",
         prompt=("Prompt ma 3200 tokenów, odpowiedź 800 tokenów. Model generuje 25 tok/s, prefill 400 tok/s. "
                 "Ile potrwa odpowiedź (bez narzutu)? Podaj wynik w sekundach z dokładnością do 0,1 s."),
         max_tokens=350,
         evaluator=has_num(40.0, 0.5, need_words=["s", "sekund", "prefill", "tok/s"]),
         expect="Prefill: 3200/400 = 8 s; decode: 800/25 = 32 s; razem 40 s.")
]


def fill() -> None:
    register(_T)
