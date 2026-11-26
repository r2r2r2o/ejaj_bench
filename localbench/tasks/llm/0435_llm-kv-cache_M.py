"""llm-kv-cache — LLM: KV cache i prefill

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-kv-cache", domain="llm", difficulty=3, lang="pl", title="LLM: KV cache i prefill",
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
