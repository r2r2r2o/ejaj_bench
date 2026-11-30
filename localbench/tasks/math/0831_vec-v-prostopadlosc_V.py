# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-v-prostopadlosc
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""vec-v-prostopadlosc — Wektory: prostopadłość i rzut (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _prostopadlosc(text: str, reference: str = '') -> tuple[float, str]:
    """Heurystyczne przypisanie czterech wyników do właściwych wielkości."""
    import re
    from localbench.util import fold_diacritics
    t = fold_diacritics((text or '').lower()).replace('−', '-')
    a = bool(re.search(r'(?<![\w])a\s*=\s*-(?:8\s*/\s*3|2[.,]667|2\s+2\s*/\s*3)(?![\d/])', t))
    coeff = bool(re.search(r'\b(?:t|wspolczynnik(?:\s+rzutu)?)\s*(?:t\s*)?(?:=|wynosi|to|jest)\s*0(?!\d|[.,]\d|/)', t))
    vector = bool(re.search(r'(?:wektor\s+rzutu|rzut(?:\s+u\s+na\s+w)?)\s*(?:jest|to|wynosi|=)?\s*(?:wektorem\s+)?(?:zerow\w*|\(\s*0\s*[,;]\s*0\s*\))', t))
    angle = bool(re.search(r'\b(?:prosty|prostym|90\s*(?:°|stopni))\b|90\s*°', t))
    ok = a and coeff and vector and angle
    return (1.0 if ok else 0.0), f'a={a} | wspolczynnik={coeff} | wektor={vector} | kat={angle}'

_T: list[Task] = [
    Task(key="vec-v-prostopadlosc", domain="wektory", level=5,
             title="Wektory: prostopadłość i rzut (very hard)",
             prompt=(
                 "u = (3, 4) i w = (a, 2).\n"
                 "a) Dla jakiego a wektory są prostopadłe?\n"
                 "b) Dla takiego a oblicz rzut u na w (współczynnik i wektor rzutu).\n"
                 "c) Jaki jest kąt między u i w? Odpowiedz jednym słowem."
             ),
             max_tokens=650,
             evaluator=_prostopadlosc,
             solution=('a) a = -8/3. b) Współczynnik t = 0; wektor rzutu to (0, 0). '
                       'c) prosty. Iloczyn skalarny wynosi zero, a oba wektory są niezerowe.'),
             expect="a = -8/3; współczynnik t = 0; wektor rzutu to (0, 0); kąt prosty (90°).")
]


def fill() -> None:
    register(_T)
