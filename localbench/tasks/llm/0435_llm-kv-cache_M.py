# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-kv-cache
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
"""llm-kv-cache — LLM: KV cache i prefill

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-kv-cache", domain="llm", level=3, lang="pl", title="LLM: KV cache i prefill",
         prompt=("Wyjaśnij rolę KV cache w generacji i dlaczego prefill jest liczony inaczej niż decode. "
                 "Jak `-fa` (flash attention) i `-b/-ub` wpływają na te fazy w llama.cpp?"),
         max_tokens=900,
         evaluator=kw([("kv cache", ["kv", "cache", "kluczy i wartości", "kluczy i wartosci", "pamięc podręczn", "pamiec podreczn"]),
                       ("prefill równoległy", ["równolegl", "rownolegl", "batch", "wszystkie tokeny naraz", "macierz"]),
                       ("decode sekwencyjny", ["sekwencyjn", "jeden token", "po jednym", "autoregres", "kolejno", "token po tokenie", "po kolei"]),
                       ("fa/batch", ["fa", "flash", "batch", "-b", "ub", "kafelk"])]),
         expect="KV cache przechowuje klucze i wartości poprzednich tokenów. Prefill przetwarza wiele "
                "pozycji równolegle, decode generuje token po tokenie. Flash Attention może ograniczać ruch "
                "pamięci; -b i -ub wyznaczają maksymalny batch logiczny i fizyczny mikro-batch. "
                "Wpływ na szybkość i pamięć zależy od modelu, sprzętu i konfiguracji.")
]


def fill() -> None:
    register(_T)
