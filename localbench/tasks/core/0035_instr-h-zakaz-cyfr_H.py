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

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_PRODUCT = re.compile(r'(?:^\s*|\bwynik\s*(?:to|wynosi|:)\s*)[„" ]*szescdziesiat\s+trzy\b')
_ARITHMETIC_PITFALL = re.compile(
    r'\b(?:latwo|pomyl\w*|uwaz\w*|blad\w*|nie nalezy|zamiast|nie wolno)\b[^.!?\n]{0,160}'
    r'\b(?:dod\w*|odj\w*|odlicz\w*|pomnoz\w*|mnoz\w*|iloczyn\w*|wielokrotnosc\w*)\b',
)


def _zakaz_cyfr(text: str, _ref: str = '') -> tuple[float, str]:
    if any(c.isdigit() for c in text):
        return 0.0, 'cyfry są zakazane w całej odpowiedzi'
    body = fold_diacritics(presentation_text(text)).lower()
    if not _PRODUCT.search(body) or re.search(r'\bwynik\s*(?:to|wynosi|:)\s*(?!szescdziesiat\s+trzy\b)\w+', body):
        return 0.0, 'brak jednoznacznego wyniku sześćdziesiąt trzy'
    if _ARITHMETIC_PITFALL.search(body):
        return 1.0, 'słowny wynik i pułapka rachunkowa'
    return 0.5, 'brak przykładu pułapki rachunkowej'

_T: list[Task] = [
    Task(key="instr-h-zakaz-cyfr", domain="instrukcje", level=4, tags=["edge", "statyczna"],
             title="Instrukcje: odpowiedź bez cyfr (hard)",
             prompt=(
                 "Masz opisać wynik dziewięciu pomnożonych przez siedem, nie używając żadnej "
                 "cyfry w całej odpowiedzi. Podaj wynik słownie i wyjaśnij jedną pułapkę "
                 "rachunkową przy tym mnożeniu; samo ostrzeżenie przed użyciem cyfr nie wystarczy."
             ),
             max_tokens=500,
             evaluator=_zakaz_cyfr,
             solution=('Wynik to sześćdziesiąt trzy. Łatwo dodać dziewięć i siedem zamiast je pomnożyć; '
                       'dodawanie daje inną wartość.'),
             expect='Wynik słownie bez cyfr oraz poprawnie opisana pułapka rachunkowa.')
]


def fill() -> None:
    register(_T)
