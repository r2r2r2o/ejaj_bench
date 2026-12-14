# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-v-pierwsza-szostka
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
"""prawd-v-pierwsza-szostka — Prawdopodobieństwo: ile rzutów do pierwszej szóstki (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import ALTERNATIVE, CORRECTION
from localbench.util import fold_diacritics

_MEAN = re.compile(
    r'(?<![„“"«])\b(?:srednio|srednia(?:\s+liczba\s+rzutow)?|(?:oczekiwana\s+liczba\s+rzutow|wartosc\s+oczekiwana)|'
    r'e\s*[\[(]\s*[a-z]\s*[\])])\s*(?:(?:[:=]|to\b|wynosi\b)\s*)?'
    r'(?=[+-]?\d|szesc\b)'
    r'((?:(?![;\n!?]|\.(?!\d)).)+)'
)
_TAIL = re.compile(
    r'\bp\s*\(\s*[a-z]\s*>\s*3\s*\)\s*[:=]\s*|'
    r'\b(?:prawdopodobienstwo|szansa),?\s+(?:ze\s+potrzeba\s+)?'
    r'(?:wiecej\s+niz\s+(?:trzy|3)|przekroczenia\s+(?:trzech|3))'
    r'(?:\s+rzut\w*)?'
    r'\s*(?:[:=]|\bwynosi\b|\bto\b)\s*'
)
_OTHER_EVENT = re.compile(r'\bp\s*\(\s*[a-z]\s*(?:<=?|≤|=|≥|>=|>)\s*\d+\s*\)\s*[:=]')
_SIX = re.compile(r'\s*(?:1\s*/\s*p\s*=\s*)?(?:6(?:[.,]0+)?|szesc)(?=$|\s|[,.—–])')
_MEAN_CONTINUATION = re.compile(r'\s*(?:[.,]\d|[-+*/^×·%]|\b(?:to\s+blad|nieprawidlow\w*)\b)')
_THREE_MISSES = re.compile(r'\(\s*5\s*/\s*6\s*\)\s*\^\s*\{?3\}?')
_VALUE = re.compile(r'(?:\d{1,40}\s*/\s*\d{1,40}|\d{1,40}(?:[.,]\d{1,40})?\s*%?)')
_PROBABILITY = Fraction(125, 216)
_CLAUSE_END = re.compile(r'[;\n!?]|\.(?!\d)')


def _rounded_probability(token: str) -> bool:
    value = scalar(token)
    if value is None:
        return False
    if '/' in token:
        return value == _PROBABILITY
    digits = re.search(r'[.,](\d+)', token)
    places = (len(digits[1]) if digits else 0) + (2 if '%' in token else 0)
    return places >= 2 and abs(value - _PROBABILITY) <= Fraction(1, 2 * 10**places)


def _waiting_time(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace(r'\left', '').replace(r'\right', '').replace(r'\%', '%').replace('{,}', ',')
    body = body.replace(r'\approx', '≈')
    mean_fields = _MEAN.findall(body)
    mean = False
    if mean_fields:
        field = mean_fields[-1]
        result = _SIX.match(field)
        mean = bool(result and not _MEAN_CONTINUATION.match(field[result.end():]) and not ALTERNATIVE.search(field))

    labels = list(_TAIL.finditer(body))
    if labels:
        tail = body[labels[-1].end():].lstrip()
        correction = list(CORRECTION.finditer(tail))
        if correction:
            tail = tail[correction[-1].end():].lstrip()
        tail = _CLAUSE_END.split(tail, maxsplit=1)[0]
    else:
        formula = _THREE_MISSES.search(body)
        tail = _CLAUSE_END.split(body[formula.start():], maxsplit=1)[0] if formula and not _OTHER_EVENT.search(body) else ''
    probability = False
    if tail and not ALTERNATIVE.search(tail):
        chain = re.split(r'=|≈|,?\s*czyli\b', tail)
        checks = []
        for part in chain:
            part = re.sub(r'^\s*okolo\s+', '', part).strip()
            if _THREE_MISSES.fullmatch(part):
                checks.append(True)
            elif _VALUE.fullmatch(part):
                checks.append(_rounded_probability(part))
            else:
                checks.append(False)
        probability = bool(checks) and all(checks)
    return (mean + probability) / 2, f'średnia liczba rzutów / P(N>3): {mean}, {probability}'

_T: list[Task] = [
    Task(key='prawd-v-pierwsza-szostka', domain='prawdopodobienstwo',
             level=5,
             tags=[],
             title='Prawdopodobieństwo: ile rzutów do pierwszej szóstki (V)',
             prompt='Rzucamy kostką aż wypadnie six. Ile rzutów wykonamy średnio i jakie jest prawdopodobieństwo, że potrzeba więcej niż trzy?',
             max_tokens=950,
              evaluator=_waiting_time,
             solution='Rozkład liczby prób do pierwszego sukcesu jest GEOMETRYCZNY z p = 1/6, więc oczekiwana liczba rzutów to 1/p = 6 — średnio sześć. Prawdopodobieństwo, że potrzeba WIĘCEJ niż trzy rzuty, to prawdopodobieństwo trzech porażek z rzędu: (5/6)^3 = 125/216 ≈ 0,579, czyli około 58%. Warto zauważyć, że mediana jest mniejsza od średniej (4 rzuty): rozkład geometryczny jest silnie skośny, bo długie serie porażek ciągną średnią w górę. To wyjaśnia, dlaczego „średnio sześć” nie znaczy „zwykle sześć”.',
             expect="""Rozkład liczby prób do pierwszego sukcesu jest GEOMETRYCZNY z p = 1/6, więc oczekiwana liczba rzutów to 1/p = 6 — średnio sześć.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 216, 125/216, 0,58, 58.""")
]


def fill() -> None:
    register(_T)
