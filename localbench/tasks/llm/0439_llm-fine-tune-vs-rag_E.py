# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-fine-tune-vs-rag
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
"""llm-fine-tune-vs-rag — LLM: fine-tuning vs RAG

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-fine-tune-vs-rag", domain="llm", level=2, lang="pl", title="LLM: fine-tuning vs RAG",
         prompt=("Kiedy wybrać fine-tuning, a kiedy RAG? Podaj po dwa kryteria i wskaż, co jest tańsze "
                 "przy zmianach wiedzy."),
         max_tokens=1000,
         evaluator=kw([("fine-tune: styl/zachowanie", ["styl", "format", "zachowan", "ton", "struktur", "szablon"]),
                       ("rag: wiedza/aktualność", ["wiedz", "aktualn", "dokument", "śwież", "swiez", "fakt"]),
                       ("rag tańszy", ["rag", "tańsz", "tansz", "szybsz", "bez treningu", "bez antren"])]),
         expect="Fine-tuning gdy trzeba zmienić zachowanie/styl/format wyjścia, a nie gdy zmieniają się fakty. "
                "RAG gdy potrzebna jest aktualna, weryfikowalna wiedza z dokumentów. Przy zmianach wiedzy RAG "
                "jest tańszy — wystarczy podmienić indeks, bez trenowania.")
]


def fill() -> None:
    register(_T)
