"""Jeden wynik liczbowy: osłona `number_is` dla kart core-v1 101–125 (i 126–150).

`number_is` czyta liczbę przy ostatniej etykiecie albo w konkluzji, ale przyjmuje
konkluzję z alternatywą („2 lub 3”) i nie widzi poprawki bez etykiety
(„160 km. Poprawka: 200 km.”). Osłona odrzuca alternatywę między liczbami
i oddaje ocenę fragmentowi po ostatniej poprawce, jeśli ten zawiera liczbę.
Atrybut `params` zostaje, bo `register()` wiąże przez niego etykietę z polecenia.
"""
from __future__ import annotations

import re
from typing import Callable

from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics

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
