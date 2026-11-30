# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-h-temperatura
# verifier_kind=rubric_judge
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
"""llm-h-temperatura — LLM: temperatura a faktyczność (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-h-temperatura", domain="llm", level=4, tags=["edge", "statyczna"],
             title="LLM: temperatura a faktyczność (hard)",
             prompt=(
                 "Zespół obniża temperaturę z 0,9 do 0,1, żeby model przestał halucynować.\n"
                 "a) Czy to zadziała? Uzasadnij.\n"
                 "b) Co temperatura zmienia, a czego nie zmienia?\n"
                 "c) Co faktycznie zmniejsza halucynacje?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["nie dodaje", "nie zwieksza", "nie zwiększa", "nie dziala", "nie działa",
                 "nie pomoze", "nie pomoże", "nie rozwiąz", "nie rozwiaz", "nie gwarantuj", "nie usuwa"],
                 ["rozkład", "rozkad", "dystrybucj", "losowo", "próbkowan", "probkowan"],
                 ["wiedzy", "wiedza", "wiedzę", "wiedze", "wagach", "pamię", "pamie"],
                 ["rag", "źródł", "zrodl", "weryfikacj", "grounding"],
             ]),
             solution=(
                 'a) Nie — niższa temperatura zmniejsza RÓŻNORODNOŚĆ, ale nie dodaje '
                 'wiedzy. Model nadal może wybrać błędną odpowiedź, tylko zrobi to '
                 'bardziej deterministycznie.\n'
                 'b) Temperatura zmienia rozkład prawdopodobieństwa przy próbkowaniu '
                 '(ostrość), a nie zawartość wiedzy w wagach ani skłonność do konfabulacji.\n'
                 'c) Halucynacje zmniejsza: RAG (podanie źródeł), weryfikacja odpowiedzi, '
                 'grounding i sprawdzanie faktów — a nie temperatura.'
             ),
             expect="""Nie; temperatura zmienia próbkowanie, nie wiedzę; RAG/grounding.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie dodaje, nie zwieksza, nie zwiększa, nie dziala, nie działa, nie pomoze, nie pomoże, nie rozwiąz, nie rozwiaz, nie gwarantuj, nie usuwa.""")
]


def fill() -> None:
    register(_T)
