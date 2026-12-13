# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-sum-2-kostki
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
"""prob-sum-2-kostki — Prawdopodobieństwo: suma dwóch kostek

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction
import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_PROBABILITY = Fraction(5, 36)
_NUMBER = r'[+-]?\d{1,40}(?:[.,]\d{1,40}|\s*/\s*[+-]?\d{1,40})?'
_VALUE = rf'{_NUMBER}(?:\s*%)?'
_SEPARATOR = r'(?:\s*(?:=|≈|~|,|\bczyli\b|\bok\b|\bokolo\b))+\s*'
_FIELD = re.compile(
    r'^(?:p(?:\s*\([^()\n]+\))?|prawdopodobienstwo|wynik|odpowiedz|ostatecznie)'
    r'\s*(?:[:=]|wynosi|jest rowne|to)\s*'
)
_CONCLUSION = re.compile(
    rf'(?P<values>{_VALUE}(?:{_SEPARATOR}{_VALUE})*)'
    r'(?:\s*\((?P<note>[^()]*)\))?(?:\s+[–—-]\s+.+)?'
)
_REPRESENTATION = re.compile(r'[+-]?\d{1,40}(?:[.,]\d{1,40}\s*%?|\s*/\s*[+-]?\d{1,40}|\s*%)')


def _decimal_places(token: str) -> int:
    parts = re.split(r'[.,]', token.rstrip('% ').strip())
    return len(parts[1]) if len(parts) == 2 else 0


def _token_check(token: str) -> tuple[bool, bool]:
    """(zgodny z 5/36, rozstrzygający): ułamek dokładny, dziesiętny poprawnie zaokrąglony."""
    percent = token.rstrip().endswith('%')
    value = scalar(token.rstrip('% ').strip())
    if value is None:
        return False, False
    if '/' in token:
        exact = value / 100 if percent else value
        return exact == _PROBABILITY, exact == _PROBABILITY
    places = _decimal_places(token) + (2 if percent else 0)
    value = value / 100 if percent else value
    consistent = abs(value - _PROBABILITY) <= Fraction(1, 2 * 10**places)
    return consistent, consistent and places >= 3


def _dice_sum_probability(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace(r'\%', '%').replace(r'\approx', '≈').replace('{,}', ',')
    body = re.sub(r'\\boxed\s*\{([^{}]*)\}', r'\1', body)
    body = re.sub(r'\bok\.', 'ok', body)
    tokens = []
    for clause in re.split(r'[\n;!?]|\.(?!\d)', body):
        clause = re.sub(r'^(?:wiec|zatem|stad|czyli|ostatecznie|lacznie)\s*,?\s+', '', clause.strip())
        for _ in range(2):
            clause = _FIELD.sub('', clause, count=1)
        conclusion = _CONCLUSION.fullmatch(clause)
        if not conclusion:
            continue
        tokens.extend(re.findall(_VALUE, conclusion['values']))
        tokens.extend(_REPRESENTATION.findall(conclusion['note'] or ''))
    checks = [_token_check(token) for token in tokens]
    ok = bool(checks) and all(consistent for consistent, _ in checks) and any(decisive for _, decisive in checks)
    return float(ok), f'deklaracje: {tokens or "brak"}; oczekiwano 5/36 lub poprawnego zaokrąglenia'


_T: list[Task] = [
    Task(key="prob-sum-2-kostki", domain="prawdopodobienstwo", level=1, lang="pl",
         title="Prawdopodobieństwo: suma dwóch kostek",
         prompt=("Rzucamy dwiema kostkami. Ile wynosi prawdopodobieństwo, że suma oczek wyniesie 8? "
                 "Format: `P = <liczba>` (ułamek lub liczba)."),
         max_tokens=350,
         evaluator=_dice_sum_probability,
         expect="P = 5/36 ≈ 0,1389 — sprzyjające pary: (2,6), (3,5), (4,4), (5,3), (6,2).")
]


def fill() -> None:
    register(_T)
