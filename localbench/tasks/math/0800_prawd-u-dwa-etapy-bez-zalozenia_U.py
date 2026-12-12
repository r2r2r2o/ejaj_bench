# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-u-dwa-etapy-bez-zalozenia
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prawd-u-dwa-etapy-bez-zalozenia — Prawdopodobieństwo: dwa etapy bez niezależności (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction
import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_NUMBER = r'[+-]?\d{1,40}(?:\s*/\s*\d{1,40}|[.,]\d{1,40})?\s*%?'
_END = r'(?![\w/%]|[.,]\d|\s*[-+·/×*])'
_CLAIM = re.compile(
    rf'\b(?:odsetek brakow|prawdopodobienstwo braku|p\(brak\w*\)|(?:koncowy )?wynik|odpowiedz|ostatecznie|czyli|zatem)'
    rf'\s*(?:to\s+|wynosi\s+|[:=]\s*|\s+)({_NUMBER}){_END}'
    r'(?!\s+(?:na\b|(?:sztuk\s+)?(?:jest\s+)?(?:dobr\w*|poprawn\w*|przechodz\w*)\b))'
)
_ALTERNATIVE = re.compile(rf'\s*(?:albo|lub|czy)\s+{_NUMBER}{_END}')
_MULTIPLY = r'\s*(?:[·⋅×*]|\\cdot|\\times)\s*'
_PASS_FIRST = r'(?:0[.,]90*|90\s*%)'
_PASS_SECOND = r'(?:0[.,]950*|95\s*%)'
_FAIL_FIRST = r'(?:0[.,]10*|10\s*%)'
_FAIL_SECOND = r'(?:0[.,]050*|5\s*%)'
_PRODUCT = rf'{_PASS_FIRST}{_MULTIPLY}{_PASS_SECOND}'
_WEIGHTED = rf'{_FAIL_FIRST}\s*\+\s*(?:{_PASS_FIRST}{_MULTIPLY}{_FAIL_SECOND}|{_FAIL_SECOND}{_MULTIPLY}{_PASS_FIRST})'
_COMPLEMENT = rf'(?:1|100\s*%)\s*-\s*\(?\s*(?:{_PRODUCT}|0[.,]8550*|85[.,]50*\s*%)\s*\)?'
_DERIVATION = re.compile(rf'(?<![\d.,])(?:{_WEIGHTED}|{_COMPLEMENT})(?=\s|=|$)')
_EQUATION = re.compile(rf'{_DERIVATION.pattern}\s*=\s*({_NUMBER}){_END}')
_SECOND_POOL = re.compile(
    rf'\b{_FAIL_SECOND}(?![\d.,])\s+(?:tylko\s+)?(?:z|od)\s+(?:ocala\w*\s+|pozostal\w*\s+)?'
    r'(?:90\b|tych(?: sztuk)?,?\s+ktor\w*\b[^.;\n]{0,40}\b(?:przeszl\w*|przetrwal\w*|ocala\w*))'
)
_REMOVE_PASS = re.compile(r'\b(?:odejm\w*|odjac|odejmu\w*|dopelnieni\w*)\b[^.;\n]{0,65}(?:\b100\s*%|\bod\s+1\b)')
_UNCONDITIONAL = re.compile(r'\b(?:dodaj\w*|sumuj\w*)\b[^.;\n]{0,55}\b5\s*%\s+z calej partii\b')
_REFERENCE = (
    'Wynik: 14,5%. Pierwsza maszyna odrzuca 10 sztuk na 100, a druga odrzuca 5% z pozostałych 90, '
    'czyli 4,5 na 100. To dwa rozłączne sposoby powstania braku. '
    'Równoważnie, odsetek braków to 1 − (0,90 × 0,95) = 0,145. '
    'Współczynnik 0,95 jest warunkowy: dotyczy sztuk, które przeszły pierwszy etap. '
    'Do tego rachunku nie trzeba zakładać niezależności.'
)


def _defects(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace(r'\%', '%').replace('{,}', ',').replace('{.}', '.')
    claims = [None if _ALTERNATIVE.match(body, match.end(1)) else scalar(match[1])
              for match in _CLAIM.finditer(body)]
    claims.extend(scalar(match[1]) for match in _EQUATION.finditer(body))
    if not claims:
        claims = [scalar(body.removesuffix('.'))]
    outcome = all(value == Fraction(29, 200) for value in claims)
    reason = bool(not _UNCONDITIONAL.search(body) and (
        _DERIVATION.search(body) or _SECOND_POOL.search(body)
        or (re.search(_PRODUCT, body) and _REMOVE_PASS.search(body))
    ))
    return (outcome + reason) / 2, f'odsetek braków: {outcome}; właściwa podstawa drugiego etapu: {reason}'

_T: list[Task] = [
    Task(key='prawd-u-dwa-etapy-bez-zalozenia', domain='prawdopodobienstwo',
             level=6,
             tags=[],
             title='Prawdopodobieństwo: dwa etapy bez niezależności (U)',
             prompt='Dwie maszyny wykonują kolejne etapy tego samego zadania. Pierwsza psuje 10% sztuk, druga 5% — ale druga psuje tylko te, które przeszły całą. Czy odsetek braków to 15%, i jak to policzyć prawidłowo?',
             max_tokens=1100,
              evaluator=_defects, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
