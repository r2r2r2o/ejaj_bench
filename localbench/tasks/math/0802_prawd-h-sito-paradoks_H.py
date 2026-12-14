# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-h-sito-paradoks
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
"""prawd-h-sito-paradoks — Prawdopodobieństwo: sito testów (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

_EXPECTED = Fraction(99, 100)
_DETECTION = re.compile(
    r'\bp\s*\([^)\n]*co\s+najmniej\s+jeden[^)\n]*\)\s*=|'
    r'\b(?:szansa|prawdopodobienstwo)(?:\s+wykrycia(?:\s+defektu)?)?\s*(?:wynosi\b|to\b|:|=)|'
    r'\b(?:wynik|odpowiedz)\s*:'
)
_FORMULA = re.compile(r'(?m)^[ \t]*1\s*-\s*[^;\n]+=[^;\n]+')
_VALUE = r'[+-]?\d{1,40}(?:[.,]\d{1,40}|\s*/\s*\d{1,40})?\s*%?'
_STANDALONE = re.compile(rf'^\s*({_VALUE})\s*(?=\.|\n|$)')
_NUMBER = re.compile(rf'^\s*({_VALUE})(?!\w|[.,]\d|\s*[-+*/^×·])')
_END = re.compile(r'\.(?=\s|$)|[;\n]')
_ALTERNATIVE = re.compile(r'\b(?:lub|albo|czy|ewentualnie)\b')
_REJECTED_VALUE = re.compile(r'^\s*(?:to|jest)\s+(?:b(?:la|le)d\w*|falszyw\w*|niepoprawn\w*)')
_FAILED_DETECTION = re.compile(
    r'\b(?:dodatkow\w*|kolejn\w*|wiecej)[^.;\n]{0,40}\btest\w*[^.;\n]{0,40}'
    r'\b(?:zmniejsz\w*|obniz\w*)\s+(?:(?:szanse|prawdopodobienstwo)\s+)?wykry\w*|'
    r'\bniezaleznosc\s+(?:testow\s+)?nie\s+ma\s+znaczenia'
)
_MORE = r'(?:kolejn\w*|dodatkow\w*|wiecej|n\s+niezaleznych|trz(?:ech|y))'
_MISS = r'(?:ryzyko\s+|szans\w*\s+|prawdopodobienstwo\s+)?(?:przeocz\w*|przegap\w*|niewykry\w*)'
_BENEFIT = re.compile(
    rf'\b{_MORE}[^.;\n]{{0,28}}\btest\w*[^.;\n]{{0,75}}'
    rf'(?:zwieksz\w*[^.;\n]{{0,36}}wykry\w*|(?:zmniejsz\w*|obniz\w*)[^.;\n]{{0,40}}{_MISS}|'
    rf'{_MISS}\s+(?:maleje|spada)|(?:maleje|spada)\s+{_MISS}|(?:szansa\s+)?wykrycia\s+rosnie)|'
    r'\bkolejn\w*\s+test\w*\s+daja\s+coraz\s+mniejsz\w*\s+przyrost\s+skutecznosci|'
    r'\b1\s*-\s*\(?\s*0[.,]1\s*\)?\s*\^\s*\{?n\b'
)


def _detection_probability(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace('{,}', ',').replace(r'\%', '%')
    matches = list(_DETECTION.finditer(body))
    corrections = list(CORRECTION.finditer(body, matches[0].end() if matches else 0))
    if corrections:
        body = body[corrections[-1].end():].lstrip()
        matches = list(_DETECTION.finditer(body))
    if matches:
        field = _END.split(body[matches[-1].end():].lstrip(), maxsplit=1)[0]
    else:
        formula = _FORMULA.search(body)
        standalone = _STANDALONE.match(body)
        field = formula[0] if formula else standalone[1] if standalone else ''
    values = []
    for part in re.split(r'=|\bczyli\b', field):
        number = _NUMBER.match(part)
        if number:
            values.append(None if _REJECTED_VALUE.match(part[number.end():]) else scalar(number[1]))
    probability = bool(values) and all(value == _EXPECTED for value in values) and not _ALTERNATIVE.search(field)
    benefit = bool(_BENEFIT.search(body) and not _FAILED_DETECTION.search(body))
    return (probability + benefit) / 2, f'wykrycie przez co najmniej jeden / efekt kolejnych testów: {probability}, {benefit}'

_T: list[Task] = [
    Task(key='prawd-h-sito-paradoks', domain='prawdopodobienstwo', level=4, tags=["edge"],
             title='Prawdopodobieństwo: sito testów (H)',
             prompt='Dwa niezależne testy wykrywają defekt z prawdopodobieństwem 0,9 każdy. Jaka jest szansa, że defekt wykryje co najmniej jeden z nich i co to znaczy dla liczby testów?',
             max_tokens=900,
              evaluator=_detection_probability,
             solution='P(co najmniej jeden) = 1 − P(żaden). Pojedynczy test przegapia defekt z prawdopodobieństwem 0,1, więc dwa niezależne testy przegapiają go z 0,1 × 0,1 = 0,01. Stąd P(wykrycia przez co najmniej jeden) = 1 − 0,01 = 0,99, czyli 99%. To pokazuje, dlaczego DWA różne testy są dużo lepsze niż jeden powtórzony: przy trzech testach przegapienie spada do 0,001. Warunek jest jednak twardy — testy muszą być NIEZALEŻNE (badać inne źródło sygnału), bo powtórzenie tego samego testu na tej samej próbce powtarza ten sam błąd. Drugą stronę stanowi FAŁSZYWY ALARM: zwiększanie czułości podnosi liczbę wyników fałszywie dodatnich.',
             expect='1 − 0,1² = 0,99 (99%), ale tylko przy niezależnych testach; rośnie też ryzyko fałszywych alarmów.')
]


def fill() -> None:
    register(_T)
