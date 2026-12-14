"""Jeden wynik liczbowy: osłona `number_is` dla kart core-v1 101–125 (i 126–150).

`number_is` czyta liczbę przy ostatniej etykiecie albo w konkluzji, ale przyjmuje
konkluzję z alternatywą („2 lub 3”) i nie widzi poprawki bez etykiety
(„160 km. Poprawka: 200 km.”). Osłona odrzuca alternatywę między liczbami
i oddaje ocenę fragmentowi po ostatniej poprawce, jeśli ten zawiera liczbę.
Atrybut `params` zostaje, bo `register()` wiąże przez niego etykietę z polecenia.
"""
from __future__ import annotations

import re
from fractions import Fraction
from typing import Callable

from localbench.answer_fields import presentation_text, scalar
from localbench.util import _rejected_mention, fold_diacritics

_NUMBER = r'[-+]?\d+(?:[.,]\d+)?'
# Liczba, opcjonalnie z jednostką („6 uczniów”, „160 km”), potem spójnik alternatywy i druga liczba.
# „czy” pominięto: w pytaniach pomocniczych („2 czy 3 ważenia?”) nie jest odpowiedzią.
ALTERNATIVE = re.compile(_NUMBER + r'\s*(?:[^\W\d_]{1,12}\.?\s*)?(?:\blub\b|\balbo\b|\bor\b|\bewentualnie\b)'
                         r'\s*(?:[^\W\d_]{1,12}\s+)?' + _NUMBER)
# Poprawka po wyniku: „Poprawka:”, „Korekta:”, „? Nie, …”, „Ostatecznie …”.
CORRECTION = re.compile(r'\b(?:poprawka|korekta|errata|sprostowanie|ostatecznie|wlasciwie)\b\s*[:,—–-]?|'
                        r'\?\s*nie\b\s*[,:—–-]?')

Evaluator = Callable[[str, str], tuple[float, str]]


_LABEL_NUMBER = re.compile(r'\s*[-+]?(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+)(?:[.,]\d+)?')


def _first_at_label(text: str, params: dict) -> float | None:
    """Pierwsza liczba przy ostatniej etykiecie z polecenia (np. `Bok:`), jeśli etykieta występuje."""
    label = params.get('label')
    if not label:
        return None
    folded = fold_diacritics(presentation_text(text)).casefold()
    stem = re.escape(fold_diacritics(label.rstrip(':')).casefold())
    matches = list(re.finditer(r'\b' + stem + r'\s*[:=]', folded))
    if not matches:
        return None
    number = _LABEL_NUMBER.match(folded, matches[-1].end())
    return float(re.sub(r'\s', '', number.group()).replace(',', '.')) if number else None


def single_answer(base: Evaluator, *, normalize: Callable[[str], str] | None = None,
                  strict_label: bool = False) -> Evaluator:
    """`strict_label` (karty 126–150): pierwsza liczba przy ostatniej etykiecie musi być wynikiem —
    `number_is` przyjmuje oczekiwaną liczbę spośród kilku przy etykiecie („Bok: 4 (8 to błąd)”)."""
    raw_base = base

    def _strict(text: str, reference: str = '') -> tuple[float, str]:
        score, detail = raw_base(text, reference)
        params = raw_base.params  # type: ignore[attr-defined]
        first = _first_at_label(text, params)
        if score > 0 and first is not None and abs(first - params['expected']) > max(params.get('tol') or 0, 1e-9):
            return 0.0, f'pierwsza liczba przy etykiecie: {first:g}, oczekiwano {params["expected"]}'
        return score, detail

    if strict_label:
        base = _strict

    def _ev(text: str, reference: str = '') -> tuple[float, str]:
        shown = presentation_text(text).replace('−', '-')
        if normalize:
            shown = normalize(shown)
        folded = fold_diacritics(shown).lower()  # ta sama długość co `shown`
        if ALTERNATIVE.search(folded):
            return 0.0, 'alternatywny wynik („X lub Y”)'
        corrections = list(CORRECTION.finditer(folded))
        if corrections:
            tail = shown[corrections[-1].end():]
            if re.search(r'\d', tail):
                score, detail = base(tail, reference)
                return score, 'po poprawce: ' + detail
        return base(shown if normalize else text, reference)

    _ev.params = raw_base.params  # type: ignore[attr-defined]
    return _ev


def keep_attributes(evaluator: Evaluator, original: Evaluator) -> Evaluator:
    """Przenosi atrybuty, które v3 i rejestr czytają z dotychczasowego evaluatora (np. `has_num`)."""
    for name in ('kind', 'expected', 'tolerance', 'expected_values'):
        if hasattr(original, name):
            setattr(evaluator, name, getattr(original, name))
    return evaluator


_DECIMAL_VALUE = re.compile(r'([+-]?\d{1,40}(?:[.,]\d{1,40})?)(?:\s*\((.*)\))?')
_VALUE_BOUNDARY = re.compile(r'\n|\.(?=\s|$)|[,;](?=\s+(?:bo|gdyz|poniewaz|uzasadnienie)\b)')
_CALCULATION = re.compile(r'[\d.,\s()^²³⁴+*/×·%-]+')
RESULT_LABEL = re.compile(r'\b(?:wynik|odpowiedz)\s*(?:[:=]|\b(?:to|wynosi)\b)')
_PARENTHESES = re.compile(r'\((?:[^()]|\([^()]*\))*\)')


def decimal_result(segment: str) -> Fraction | None:
    """Jedna liczba dziesiętna; opcjonalny nawias zawiera tylko objaśnienie."""
    number = _DECIMAL_VALUE.fullmatch(segment.strip().removesuffix('.'))
    if not number or (number[2] and re.match(
        r'\s*(?:to\s+)?(?:blad|bledn\w*|niepoprawn\w*|lub|albo)\b', number[2]
    )):
        return None
    return scalar(number[1])


def _labelled_result(body: str, label: re.Pattern) -> str | None:
    """Ostatnia deklaracja poza nawiasami; etykieta odrzuconej liczby nie jest deklaracją."""
    notes = list(_PARENTHESES.finditer(body))
    labels = [match for match in label.finditer(body)
              if not any(note.start() < match.start() < note.end() for note in notes)]
    if not labels:
        return None

    rejected = set()
    for match in reversed(labels):
        field = decimal_field(body[match.end():])
        prefix = body[max(0, match.start() - 40):match.end()].rstrip()
        value = decimal_result(field)
        if _rejected_mention(prefix, '') or _rejected_mention(prefix.rstrip(':=').rstrip(), ''):
            if value is not None:
                rejected.add(value)
            continue
        return '' if value in rejected else field
    return ''


def decimal_answer(text: str, label: re.Pattern, *, unit: str = '') -> Fraction | None:
    """Ostatnia deklaracja wyniku albo końcowa wartość w rachunku bez etykiety."""
    body = fold_diacritics(presentation_text(text)).casefold()
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():].strip()
    field = _labelled_result(body, label)
    if field is None:
        field = decimal_field(body.splitlines()[-1] if body else '')
    if ALTERNATIVE.search(field):
        return None
    if unit:
        field = re.sub(rf'(?<=\d)\s*(?:{unit})(?=\s*(?:\(|$))', '', field)
    if (value := decimal_result(field)) is not None:
        return value
    *calculations, result = field.split('=')
    if any(not _CALCULATION.fullmatch(part.strip()) or decimal_result(part) is not None
           for part in calculations):
        return None
    return decimal_result(result)


def decimal_field(text: str) -> str:
    """Granica pola liczbowego; przecinek dziesiętny i lista liczb pozostają w polu."""
    return _VALUE_BOUNDARY.split(text, maxsplit=1)[0].strip()


def exact_decimal_result(expected: int | Fraction, label: re.Pattern = RESULT_LABEL, *,
                         unit: str = '', base: Evaluator | None = None) -> Evaluator:
    def evaluate(text: str, _ref: str = '') -> tuple[float, str]:
        value = decimal_answer(text, label, unit=unit)
        return float(value == expected), f'wynik: oczekiwano {expected}'

    if base is not None:
        evaluate.params = base.params
    return evaluate


KM_PER_HOUR = r'km\s*/\s*h|kilometr(?:y|ow)?\s+na\s+godzine'


_UNIT_VALUE = (r'\s*([+-]?(?:\d{{1,3}}(?:[   ]\d{{3}})+|\d+)(?:[.,]\d+)?)\s*(?:{unit})'
               r'(?![^\W\d_])\s*(?:\((.*)\))?\s*')


def _top_level_parts(field: str) -> list[str]:
    """Człony rachunku rozdzielone `=` poza nawiasami."""
    parts, depth, start = [], 0, 0
    for i, char in enumerate(field):
        depth += (char == '(') - (char == ')')
        if char == '=' and depth == 0:
            parts.append(field[start:i])
            start = i + 1
    return [*parts, field[start:]]


def unit_answer(text: str, label: re.Pattern, unit: str) -> Fraction | None:
    """Karty 188–237: wartość w wymaganej jednostce z ostatniej deklaracji (`Q = … = 252 kJ`).

    Z deklaracji (bez niej: z ostatniego wiersza) bierze ostatni człon rachunku zapisany
    w jednostce `unit`; inna jednostka, alternatywa albo nawias odrzucający wynik dają `None`.
    """
    body = fold_diacritics(presentation_text(text)).casefold().replace('−', '-')
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():].strip()
    field = _labelled_result(body, label)
    if field is None:
        lines = [line for line in body.splitlines() if line.strip()]
        field = decimal_field(lines[-1]) if lines else ''
    if ALTERNATIVE.search(field):
        return None
    pattern = re.compile(_UNIT_VALUE.format(unit=unit))
    values = [match for part in _top_level_parts(field)
              if (match := pattern.fullmatch(part.strip().removesuffix('.')))]
    if not values or (values[-1][2] and _REJECTED_NOTE.match(values[-1][2])):
        return None
    return scalar(''.join(values[-1][1].split()))


_INTEGER_FIELD = re.compile(r'([+-]?(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+))(?:\s*\((.*)\))?')
_REJECTED_NOTE = re.compile(r'\s*(?:to\s+)?(?:blad|bledn\w*|niepoprawn\w*|lub|albo)\b')


def exact_integer_answer(base: Evaluator, label: re.Pattern) -> Evaluator:
    """Z etykiety lub ostatniego członu rachunku odczytuje jedną liczbę całkowitą."""
    def evaluate(text: str, reference: str = '') -> tuple[float, str]:
        body = fold_diacritics(presentation_text(text)).casefold()
        result = _labelled_result(body, label)
        if result is None:
            last_line = body.splitlines()[-1] if body else ''
            result = last_line.strip().removesuffix('.')
            if not _INTEGER_FIELD.fullmatch(result):
                result = re.split(r'(?<![<>=!/])=(?!=)', last_line)[-1]
        integer = _INTEGER_FIELD.fullmatch(result.strip().removesuffix('.'))
        if not integer or (integer[2] and _REJECTED_NOTE.match(integer[2])):
            return 0.0, 'brak jednego całkowitego wyniku'
        return base(''.join(integer[1].split()), reference)

    evaluate.params = base.params
    return single_answer(evaluate)
