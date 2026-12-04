# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-collocations
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""en-collocations — Collocations

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.english_review import numbered_english_words

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."


def _collocations(text: str, _ref: str = '') -> tuple[float, str]:
    fields = numbered_english_words(text, 4)
    choices = ({'on', 'upon'}, {'of', 'in'}, {'at'}, {'in'})
    ok = bool(fields) and all(word in allowed for word, allowed in zip(fields, choices, strict=True))
    return (1.0 if ok else 0.0), 'poprawne przyimki' if ok else 'wymagany poprawny przyimek w każdym polu'


_T: list[Task] = [
    Task(
        key="en-collocations", domain="angielski", level=2, lang="en", system=EN_SYSTEM,
        title="Collocations",
        prompt=(
            "Fill in the missing preposition: 1) depend ___ , 2) consist ___ , 3) good ___ maths, 4) interested ___ .\n"
            "Format: `1) ..., 2) ..., 3) ..., 4) ...`."
        ),
        max_tokens=200,
        evaluator=_collocations,
        expect="1) on, 2) of, 3) at, 4) in",
    )
]


def fill() -> None:
    register(_T)
