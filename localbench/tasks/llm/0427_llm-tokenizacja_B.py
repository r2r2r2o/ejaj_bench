# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-tokenizacja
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
"""llm-tokenizacja — LLM: tokenizacja

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-tokenizacja", domain="llm", level=1, lang="pl", title="LLM: tokenizacja",
         prompt=("Wyjaśnij w 3 zdaniach, czym jest token w modelach językowych i dlaczego koszt/czas odpowiedzi "
                 "liczy się w tokenach, a nie w znakach. Podaj przybliżoną relację token/znak dla angielskiego."),
         max_tokens=400,
         evaluator=kw([("podjednostka", ["podjednostk", "fragment", "kawałek", "kawalek", "cząstk", "czastk", "subword", "BPE"]),
                       ("koszt/czas", ["koszt", "cena", "czas", "t/s", "wolniej", "szybkość"]),
                       ("relacja", ["4", "~4", "około 4", "0.75", "⅘", "trzy czwarte"])]),
         expect="Token = podjednostka tekstu (BPE/subword). Koszt i czas liczone per token, bo model przetwarza "
                "tokeny, nie znaki. Dla angielskiego ~4 znaki na token (0,75 słowa na token).")
]


def fill() -> None:
    register(_T)
