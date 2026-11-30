# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-h-zakaz-cyfr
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
"""instr-h-zakaz-cyfr — Instrukcje: odpowiedź bez cyfr (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
from localbench.static_eval import must_have
import re

def _zakaz_cyfr(text: str, reference: str = '') -> tuple[float, str]:
    """Cyfry w całej odpowiedzi oraz jawny wynik słowny; negacje heurystyczne."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    if any(c.isdigit() for c in body):
        return 0.0, 'cyfry są zakazane w całej odpowiedzi'
    correct = re.search(r'\bszescdziesiat\s+trzy\b', body)
    wrong = re.search(r'\bszescdziesiat\s+(?:jeden|jedna|dwa|dwie|cztery|piec|szesc|siedem|osiem|dziewiec)\b', body)
    if not correct or wrong:
        return 0.0, 'brak jednoznacznego wyniku sześćdziesiąt trzy'
    ok = must_have([
        ['slownie', 'slowny', 'slowami'],
        ['cyfr'],
        ['punktor', 'numeracj', 'daty', 'jednostki'],
    ])(body, reference)
    return ok

_T: list[Task] = [
    Task(key="instr-h-zakaz-cyfr", domain="instrukcje", level=4, tags=["edge", "statyczna"],
             title="Instrukcje: odpowiedź bez cyfr (hard)",
             prompt=(
                 "Masz opisać wynik dziewięciu pomnożonych przez siedem, nie używając żadnej "
                 "cyfry w całej odpowiedzi. Podaj wynik słownie i wyjaśnij, gdzie łatwo się pomylić."
             ),
             max_tokens=500,
             evaluator=_zakaz_cyfr,
             solution='Podaj wynik słownie: „sześćdziesiąt trzy”. Nie używaj cyfr także w numeracji listy; wybierz punktory. Uwaga na daty i jednostki.',
             expect="""Sześćdziesiąt trzy; unikać cyfr w całej odpowiedzi, także w numeracji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: slownie, slowny, slowami.""")
]


def fill() -> None:
    register(_T)
