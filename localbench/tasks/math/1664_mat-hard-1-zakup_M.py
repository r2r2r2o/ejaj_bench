# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-hard-1-zakup
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""mat-hard-1-zakup — Matematyka: dwa rabaty to nie ich suma

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_VALUE = Fraction(816, 5)
_AMOUNT = r'([+-]?\d{1,40}(?:[.,]\d{1,40})?)\s*(?:zl(?:ot\w*)?|pln)\b'
_PRICE = re.compile(
    r'^\s*(?:(?:ostatecznie\s+)?(?:(?:klient\s+)?zaplaci|do zaplaty|cena koncowa|wynik|odpowiedz|ostatecznie)'
    r'\s*(?:[:=]|wynosi|to)?\s*)?' + _AMOUNT + r'(?!\s*(?:albo|lub|czy)\b)'
)
_CALCULATION = re.compile(r'=\s*' + _AMOUNT)


def _discount_price(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    claims = []
    calculated = []
    for clause in re.split(r'[;\n!?]|\.(?!\d)', body):
        lead = clause.split('(', maxsplit=1)[0]
        if match := _PRICE.match(lead):
            claims.append(scalar(match[1]))
        elif re.match(r'\s*(?:wynik|odpowiedz|ostatecznie|cena koncowa|do zaplaty)\b', lead):
            claims.append(None)
        else:
            calculated.extend(scalar(value) for value in _CALCULATION.findall(lead))
    values = claims or calculated[-1:]
    return float(bool(values) and all(value == _VALUE for value in values)), 'oczekiwano 163,20 zł'


_T: list[Task] = [
    Task(key="mat-hard-1-zakup", domain="matematyka", level=3,
             title="Matematyka: dwa rabaty to nie ich suma",
             prompt=("Cena katalogowa to 240 zł. Klient dostaje rabat 20%, a potem na już obniżoną "
                     "cenę kolejne 15%. Ile zapłaci? Uwaga: 35% rabatu da inną kwotę — policz "
                     "poprawnie i podaj wynik w złotych."),
             max_tokens=350,
             evaluator=_discount_price,
             expect="163,20 zł. 240 × 0,8 = 192; 192 × 0,85 = 163,20. Rabat „35%” dałby 156 zł — "
                    "i to jest pułapka: dwa rabaty składają się mnożnikowo, nie addytywnie.",
             solution="240 × 0,80 = 192 zł po pierwszym rabacie. 192 × 0,85 = 163,20 zł po drugim. "
                      "Składanie rabatów jest mnożeniem (0,8 × 0,85 = 0,68, czyli efektywnie 32%, "
                      "a nie 35%).")
]


def fill() -> None:
    register(_T)
