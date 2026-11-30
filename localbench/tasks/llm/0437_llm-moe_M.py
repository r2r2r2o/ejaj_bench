# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-moe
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
"""llm-moe — LLM: Mixture of Experts

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-moe", domain="llm", level=3, lang="pl", title="LLM: Mixture of Experts",
         prompt=("Czym jest MoE? Wyjaśnij, dlaczego liczba parametrów aktywnych jest mniejsza niż całkowita "
                 "i jaki to ma wpływ na wymagania RAM/VRAM w llama.cpp (flaga `-ncmoe`)."),
         max_tokens=500,
         evaluator=kw([("router", ["router", "bram", "gate", "ekspert", "expert"]),
                       ("top-k", ["top-k", "top k", "najlepsz", "kilku ekspert", "2 z"]),
                       ("aktywne mniejsze", ["aktywn", "mniejsz", "nie wszystkie", "częś", "czesc"]),
                       ("ram", ["ram", "vram", "pamięc", "pamiec", "offload", "ncmoe", "gguf"])]),
         expect="MoE ma wielu ekspertów, ale router wybiera top-k (np. 2) na token, więc aktywne parametry to "
                "ułamek całości — szybciej przy tej samej pamięci na wagi (całość nadal musi być w RAM/VRAM). "
                "W llama.cpp -ncmoe przenosi warstwy ekspertów na CPU, gdy VRAM nie mieści całego modelu.")
]


def fill() -> None:
    register(_T)
