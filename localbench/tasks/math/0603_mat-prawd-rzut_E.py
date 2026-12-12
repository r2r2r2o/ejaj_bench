# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-prawd-rzut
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""mat-prawd-rzut — Matematyka: rzuty kostką

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction
import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_PROBABILITY = Fraction(1, 6)
_NUMBER = r'[+-]?\d{1,40}(?:[.,]\d{1,40}|\s*/\s*[+-]?\d{1,40})?'
_VALUE = rf'{_NUMBER}(?:\s*%)?'
_SEPARATOR = r'(?:=|≈|~|,\s+|\bczyli\b)'
_FIELD = re.compile(
    r'^(?:p(?:\s*\([^()\n]+\))?|prawdopodobienstwo|wynik|odpowiedz|ostatecznie|ulamek|procent)'
    r'\s*[:=]\s*'
)
_CONCLUSION = re.compile(
    rf'(?P<values>{_VALUE}(?:\s*{_SEPARATOR}\s*{_VALUE})*)'
    rf'(?:\s*\(\s*(?P<percent>{_NUMBER}\s*%)\s*\))?'
    r'(?:\s*\([^()]*[a-z][^()]*\)|\s+[–—]\s+.+)?'
)


def _rounded_percentage(token: str) -> bool:
    value = scalar(token[:-1])
    if value is None:
        return False
    expected = 100 * _PROBABILITY
    if '/' in token:
        return value == expected
    places = re.split(r'[.,]', token[:-1].strip())
    digits = len(places[1]) if len(places) == 2 else 0
    return abs(value - expected) <= Fraction(1, 2 * 10**digits)


def _dice_probability(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace(r'\%', '%').replace(r'\approx', '≈').replace('{,}', ',')
    fractions, percents = [], []
    for clause in re.split(r'[\n;!?]|\.(?!\d)', body):
        clause = re.sub(r'^(?:wiec|zatem|stad)\s+', '', clause.strip())
        conclusion = _CONCLUSION.fullmatch(_FIELD.sub('', clause, count=1))
        if not conclusion:
            continue
        values = re.findall(_VALUE, conclusion['values'])
        if conclusion['percent']:
            values.append(conclusion['percent'])
        for value in values:
            (percents if value.endswith('%') else fractions).append(value)

    fraction_ok = any('/' in token for token in fractions) and all(scalar(token) == _PROBABILITY for token in fractions)
    percent_ok = bool(percents) and all(_rounded_percentage(token) for token in percents)
    return (int(bool(fraction_ok)) + int(percent_ok)) / 2, f"ułamek={'ok' if fraction_ok else 'NIE'} | procent={'ok' if percent_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="mat-prawd-rzut", domain="matematyka", level=2, lang="pl", title="Matematyka: rzuty kostką",
         prompt=("Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że suma oczek wyniesie 7? "
                 "Podaj ułamek i procent. Format: `P = <ułamek> = <procent>%`."),
         max_tokens=350,
          evaluator=_dice_probability,
         expect="P = 1/6 ≈ 16,7% (6 sprzyjających z 36).")
]


def fill() -> None:
    register(_T)
