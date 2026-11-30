# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-h-format-narzucony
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
"""instr-h-format-narzucony — Instrukcje: zgodność formatu i limitu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _trzy_punkty_mozliwe(text: str, _reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    possible = bool(re.search(r'(?<!nie )\b(?:mozna\s+spelnic|da\s+sie\s+spelnic|sa\s+wykonalne|sa\s+zgodne|nie\s+sa\s+sprzeczne|brak\s+sprzecznosci)', body))
    points = bool(re.search(r'\b(?:trzy|trzech|3)\s+(?:punkt\w*|zdan\w*)', body))
    limit = bool(re.search(r'\b(?:limit\w*|dwudziest\w*|20|szesc\s+slow|sześć\s+słów)', body))
    if possible and points and limit:
        return 1.0, 'trzy krótkie zdania mogą spełnić limit'
    return 0.0, 'wymagana wykonalność trzech zdań w limicie słów'

_T: list[Task] = [
    Task(key="instr-h-format-narzucony", domain="instrukcje", level=4, tags=["edge", "statyczna"],
             title="Instrukcje: zgodność formatu i limitu (hard)",
             prompt=(
                 "Polecenie brzmi: „odpowiedz w dokładnie trzech punktach, każdy po jednym zdaniu, "
                 "łącznie maksymalnie 20 słów”. Gdzie jest problem i jak go rozstrzygnąć?"
             ),
             max_tokens=500,
             evaluator=_trzy_punkty_mozliwe,
             solution=(
                 "Warunki można spełnić: trzy punkty po jednym zdaniu zmieszczą się w limicie 20 słów. "
                 "Na przykład: ‘Kot śpi.’, ‘Pies biega.’, ‘Ptak śpiewa.’ To łącznie sześć słów. "
                 "Długi temat może wymagać skrócenia, ale żaden warunek nie musi zostać poświęcony."
             ),
             expect="Tak — da się spełnić: trzy zdania, łącznie mniej niż 20 słów (limit).")
]


def fill() -> None:
    register(_T)
